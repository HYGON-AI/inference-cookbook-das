"""Exploratory HY4 TP4 load sweep with separate 10/20-ms TPOT results."""

import argparse
import asyncio
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import random
import time


ROOT = Path(__file__).resolve().parent
RECIPE = ROOT.parent / "benchmark_tp4.py"


def summarize(result, ttft_limit_ms):
    latency_keys = ("mean_ttft_ms", "p99_ttft_ms", "mean_tpot_ms", "p99_tpot_ms")
    metrics = {key: float(result[key]) for key in latency_keys}
    count = result["completed"]
    if (count <= 0 or any(len(result[key]) != count
                          for key in ("latencies", "ttfts", "output_lens"))
            or any(length <= 1 for length in result["output_lens"])):
        raise RuntimeError("Incomplete per-request latency or token data")
    if not all(math.isfinite(result[key]) and result[key] >= 0 for key in latency_keys):
        raise RuntimeError("Non-finite or negative latency metric")
    duration = result["duration"]
    if not math.isfinite(duration) or duration <= 0:
        raise RuntimeError("Invalid benchmark duration")
    tpots = [float(1000 * (latency - ttft) / (length - 1))
             for latency, ttft, length in zip(
                 result["latencies"], result["ttfts"], result["output_lens"])]
    if not all(math.isfinite(value) and value >= 0 for value in tpots):
        raise RuntimeError("Invalid per-request TPOT")
    return {
        "request_qps": float(result["request_throughput"]),
        "output_token_s": float(result["output_throughput"]),
        "ttft_limit_ms": ttft_limit_ms,
        **metrics,
        "thresholds": {
            str(limit): {
                "mean_tpot_below_limit": metrics["mean_tpot_ms"] < limit,
                "p99_tpot_below_limit": metrics["p99_tpot_ms"] < limit,
                "mean_ttft_below_limit": (
                    metrics["mean_ttft_ms"] < ttft_limit_ms
                    if ttft_limit_ms is not None else None),
                "p99_ttft_below_limit": (
                    metrics["p99_ttft_ms"] < ttft_limit_ms
                    if ttft_limit_ms is not None else None),
                "combined_mean_pass": (
                    metrics["mean_tpot_ms"] < limit and metrics["mean_ttft_ms"] < ttft_limit_ms
                    if ttft_limit_ms is not None else None),
                "combined_p99_pass": (
                    metrics["p99_tpot_ms"] < limit and metrics["p99_ttft_ms"] < ttft_limit_ms
                    if ttft_limit_ms is not None else None),
                "requests_below_tpot_limit": sum(value < limit for value in tpots),
                "tpot_only_goodput_qps": sum(value < limit for value in tpots) / duration,
                "tpot_and_ttft_goodput_qps": (
                    sum(value < limit and ttft * 1000 < ttft_limit_ms
                        for value, ttft in zip(tpots, result["ttfts"])) / duration
                    if ttft_limit_ms is not None else None
                ),
            } for limit in (10, 20)
        },
    }


async def main(args):
    import aiohttp
    from vllm.benchmarks.serve import TaskType, benchmark
    from vllm.tokenizers import get_tokenizer

    spec = importlib.util.spec_from_file_location("hy4_cookbook_helpers", RECIPE)
    helpers = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helpers)
    helpers.INPUT_LEN = args.input_len
    helpers.OUTPUT_LEN = args.output_len
    helpers.PREFIX_LEN = int(args.input_len * args.prefix_hit_rate)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    args.base_url = args.base_url.rstrip("/")
    helpers.write_json(args.output_dir / "metadata.json", {
        "started_unix": time.time(), "base_url": args.base_url,
        "input_tokens": args.input_len, "output_tokens": args.output_len,
        "prefix_tokens": helpers.PREFIX_LEN, "seed": args.seed,
        "concurrency": args.concurrency, "requests_per_concurrency": args.requests_per_concurrency,
        "request_rate": args.request_rate if math.isfinite(args.request_rate) else "inf",
        "ttft_limit_ms": args.ttft_limit_ms, "profile": args.profile,
        "purpose": "Exploratory workload; customer lengths and SLA percentile unconfirmed",
        "limitations": [
            "Small samples do not establish a P99 SLA or maximum sustainable QPS.",
            "Infinite arrival rate with a concurrency cap is a closed-loop load sweep.",
            "Finite-rate runs also retain the client concurrency cap and queue-time data.",
            "Profiling changes timings; keep those results separate from performance runs.",
            "Random token input does not establish acceptance rates for customer agent prompts.",
        ],
        "helper_sha256": hashlib.sha256(RECIPE.read_bytes()).hexdigest(),
        "driver_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    })
    tokenizer = get_tokenizer(args.tokenizer)
    if tokenizer.vocab_size < 100000:
        raise RuntimeError("Unexpected tokenizer vocabulary")
    rng = random.Random(args.seed)
    prefix = [rng.randrange(1000, 100000) for _ in range(helpers.PREFIX_LEN)]
    async with aiohttp.ClientSession(trust_env=False) as session:
        async with session.get(args.base_url + "/v1/models", timeout=30) as response:
            response.raise_for_status()
            models = (await response.json())["data"]
        if not any(model["id"] == args.model
                   and model["max_model_len"] >= args.input_len + args.output_len
                   for model in models):
            raise RuntimeError("Unexpected model or insufficient max_model_len")

        async def control(route, payload=None):
            async with session.post(args.base_url + route, json=payload,
                                    timeout=aiohttp.ClientTimeout(total=180)) as response:
                response.raise_for_status()
                await response.read()

        async def stage(label, concurrency, requests, profile=False):
            before = await helpers.snapshot(session, args.base_url)
            if any(before[key] for key in helpers.GAUGES):
                raise RuntimeError("Owned service is busy")
            if profile:
                await control("/start_profile", {
                    "profile_prefix": f"{args.profile}_{label}",
                    "delay_iterations": 64 if args.profile == "decode" else 0,
                    "max_iterations": 16 if args.profile == "decode" else 4,
                })
            print(f"START {label}: concurrency={concurrency}, requests={len(requests)}", flush=True)
            try:
                result = await asyncio.wait_for(benchmark(
                    task_type=TaskType.GENERATION, endpoint_type="vllm",
                    api_url=args.base_url + "/v1/completions", base_url=args.base_url,
                    model_id=args.model, model_name=args.model, tokenizer=tokenizer,
                    input_requests=requests, logprobs=None,
                    request_rate=args.request_rate if label.endswith("measure") else float("inf"),
                    burstiness=1.0, disable_tqdm=True, num_warmups=0, profile=False,
                    selected_percentile_metrics=["ttft", "tpot", "itl", "e2el"],
                    selected_percentiles=[50, 90, 95, 99], ignore_eos=True,
                    goodput_config_dict=None, max_concurrency=concurrency,
                    lora_modules=None, extra_headers=None,
                    extra_body={"temperature": 0.6, "top_p": 0.95},
                    ready_check_timeout_sec=0,
                ), timeout=1800)
            finally:
                if profile:
                    await control("/stop_profile")
            after = await helpers.snapshot(session, args.base_url)
            deltas = {key: after[key] - before[key] for key in helpers.COUNTERS}
            queries, hits = deltas[helpers.COUNTERS[0]], deltas[helpers.COUNTERS[1]]
            hit_pct = 100 * hits / queries if queries else None
            drafts = deltas[helpers.COUNTERS[3]]
            accepted = deltas[helpers.COUNTERS[5]]
            valid = (
                result["completed"] == len(requests) and result["failed"] == 0
                and result["input_lens"] == [args.input_len] * len(requests)
                and result["output_lens"] == [requests[0].expected_output_len] * len(requests)
                and all(value >= 0 for value in deltas.values())
            )
            if label.endswith("measure"):
                valid = valid and hit_pct is not None and abs(hit_pct - 100 * args.prefix_hit_rate) <= 0.1
            record = {
                "stage": label, "concurrency": concurrency, "valid": valid,
                "benchmark": result, "counter_deltas": deltas,
                "prefix_hit_pct": hit_pct, "preemptions": deltas[helpers.COUNTERS[2]],
                "spec_acceptance_length": 1 + accepted / drafts if drafts else None,
            }
            helpers.write_json(args.output_dir / (label + ".json"), record)
            if not valid:
                raise RuntimeError(f"Invalid requests, token counts, prefix hits or counters: {label}")
            if label.endswith("measure"):
                row = {"concurrency": concurrency, "requests": len(requests),
                       **summarize(result, args.ttft_limit_ms),
                       "prefix_hit_pct": hit_pct, "preemptions": record["preemptions"],
                       "spec_acceptance_length": record["spec_acceptance_length"]}
                print("MEASURE " + json.dumps(row, allow_nan=False), flush=True)
                return row

        await stage("prime", 1, helpers.make_requests(prefix, args.seed + 10000, 2, 1))
        rows = []
        for concurrency in args.concurrency:
            seed = args.seed + concurrency * 100000
            await stage(f"c{concurrency}_warmup", concurrency,
                        helpers.make_requests(prefix, seed, concurrency, 64))
            rows.append(await stage(
                f"c{concurrency}_measure", concurrency,
                helpers.make_requests(prefix, seed + 50000,
                                      args.requests_per_concurrency * concurrency, args.output_len),
                profile=args.profile != "none",
            ))
            helpers.write_json(args.output_dir / "summary.json", rows)
        async with session.get(args.base_url + "/health", timeout=30) as response:
            response.raise_for_status()
        helpers.write_json(args.output_dir / "complete.json", {"finished_unix": time.time()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:18080")
    parser.add_argument("--model", default="hy4-flash-int4-w4a8")
    parser.add_argument("--tokenizer", default="/model")
    parser.add_argument("--input-len", type=int, default=61440)
    parser.add_argument("--output-len", type=int, default=6144)
    parser.add_argument("--prefix-hit-rate", type=float, default=0.85)
    parser.add_argument("--concurrency", type=int, nargs="+", default=[1, 2, 4, 8])
    parser.add_argument("--requests-per-concurrency", type=int, default=1)
    parser.add_argument("--request-rate", type=float, default=float("inf"))
    parser.add_argument("--ttft-limit-ms", type=float)
    parser.add_argument("--profile", choices=["none", "prefill", "decode"], default="none")
    parser.add_argument("--seed", type=int, default=2026120401)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    if (args.input_len <= 0 or args.output_len <= 1 or args.requests_per_concurrency <= 0
            or not 0 <= args.prefix_hit_rate < 1 or args.request_rate <= 0
            or math.isnan(args.request_rate) or any(value <= 0 for value in args.concurrency)
            or len(set(args.concurrency)) != len(args.concurrency)
            or (args.ttft_limit_ms is not None
                and (not math.isfinite(args.ttft_limit_ms) or args.ttft_limit_ms <= 0))):
        parser.error("Invalid workload or load parameters")
    asyncio.run(main(args))

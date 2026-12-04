"""Reproduce the HY4 Flash TP4 61440/6144-token, 85%-prefix workload."""

import argparse
import asyncio
import csv
import hashlib
import json
import math
from pathlib import Path
import random


INPUT_LEN = 61440
OUTPUT_LEN = 6144
PREFIX_LEN = 52224
COUNTERS = (
    "vllm:prefix_cache_queries_total",
    "vllm:prefix_cache_hits_total",
    "vllm:num_preemptions_total",
    "vllm:spec_decode_num_drafts_total",
    "vllm:spec_decode_num_draft_tokens_total",
    "vllm:spec_decode_num_accepted_tokens_total",
)
GAUGES = ("vllm:num_requests_running", "vllm:num_requests_waiting")
LATENCIES = ("mean_ttft_ms", "p99_ttft_ms", "mean_tpot_ms", "p99_tpot_ms")


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")


def make_requests(prefix, seed, count, output_len):
    from vllm.benchmarks.datasets import SampleRequest

    requests = []
    for index in range(count):
        rng = random.Random(seed + index)
        tail = [rng.randrange(1000, 100000) for _ in range(INPUT_LEN - PREFIX_LEN)]
        requests.append(SampleRequest(
            prompt=prefix + tail,
            prompt_len=INPUT_LEN,
            expected_output_len=output_len,
            request_id=f"hy4-tp4-{seed}-{index}",
            request_overrides={"seed": seed + index},
        ))
    return requests


async def snapshot(session, base_url):
    from prometheus_client.parser import text_string_to_metric_families

    async with session.get(base_url + "/metrics", timeout=30) as response:
        response.raise_for_status()
        body = await response.text()
    wanted = set(COUNTERS + GAUGES)
    values = {}
    for family in text_string_to_metric_families(body):
        for sample in family.samples:
            if sample.name in wanted:
                values[sample.name] = values.get(sample.name, 0.0) + sample.value
    if wanted - values.keys() or not all(math.isfinite(v) for v in values.values()):
        raise RuntimeError("Missing or non-finite server metrics; use the pinned image")
    return values


async def run_stage(args, session, tokenizer, stage, concurrency, requests):
    from vllm.benchmarks.serve import TaskType, benchmark

    before = await snapshot(session, args.base_url)
    if any(before[key] != 0 for key in GAUGES):
        raise RuntimeError("Server is busy; wait for all other requests to finish")
    result = await asyncio.wait_for(benchmark(
        task_type=TaskType.GENERATION,
        endpoint_type="vllm",
        api_url=args.base_url + "/v1/completions",
        base_url=args.base_url,
        model_id=args.model,
        model_name=args.model,
        tokenizer=tokenizer,
        input_requests=requests,
        logprobs=None,
        request_rate=float("inf"),
        burstiness=1.0,
        disable_tqdm=True,
        num_warmups=0,
        profile=False,
        selected_percentile_metrics=["ttft", "tpot", "itl", "e2el"],
        selected_percentiles=[50, 90, 95, 99],
        ignore_eos=True,
        goodput_config_dict={"ttft": 10000, "tpot": 40},
        max_concurrency=concurrency,
        lora_modules=None,
        extra_headers=None,
        extra_body={"temperature": 0.6, "top_p": 0.95},
        ready_check_timeout_sec=0,
    ), timeout=3600)
    after = await snapshot(session, args.base_url)
    deltas = {key: after[key] - before[key] for key in COUNTERS}
    if any(value < 0 for value in deltas.values()):
        raise RuntimeError("Server counters reset during the benchmark")
    queries, hits = deltas[COUNTERS[0]], deltas[COUNTERS[1]]
    drafts, accepted = deltas[COUNTERS[3]], deltas[COUNTERS[5]]
    hit_pct = 100 * hits / queries if queries else None
    valid = (
        result["completed"] == len(requests)
        and result["failed"] == 0
        and result["input_lens"] == [INPUT_LEN] * len(requests)
        and result["output_lens"] == [requests[0].expected_output_len] * len(requests)
        and all(math.isfinite(result[key]) and result[key] >= 0 for key in LATENCIES)
    )
    if stage.endswith("_measure"):
        valid = valid and hit_pct is not None and abs(hit_pct - 85) <= 0.1
    record = {
        "stage": stage,
        "concurrency": concurrency,
        "request_count": len(requests),
        "valid": valid,
        "benchmark": result,
        "metrics_before": before,
        "metrics_after": after,
        "counter_deltas": deltas,
        "prefix_hit_pct": hit_pct,
        "preemptions": deltas[COUNTERS[2]],
        "spec_acceptance_length": 1 + accepted / drafts if drafts else None,
    }
    write_json(args.output_dir / f"{stage}.json", record)
    if not valid:
        raise RuntimeError(f"Invalid requests, lengths, latencies or prefix hits: {stage}")
    print(f"DONE {stage}: output_tok_s={result['output_throughput']:.2f}, "
          f"prefix_hit_pct={hit_pct}, preemptions={record['preemptions']}", flush=True)
    return {
        "concurrency": concurrency,
        "requests": len(requests),
        "output_token_s": result["output_throughput"],
        **{key: result[key] for key in LATENCIES},
        "prefix_hit_pct": hit_pct,
        "preemptions": record["preemptions"],
        "spec_acceptance_length": record["spec_acceptance_length"],
        "sla_mean": result["mean_ttft_ms"] < 10000 and result["mean_tpot_ms"] < 40,
        "sla_p99": result["p99_ttft_ms"] < 10000 and result["p99_tpot_ms"] < 40,
    }


async def main(args):
    import aiohttp
    from vllm.tokenizers import get_tokenizer

    args.base_url = args.base_url.rstrip("/")
    args.output_dir.mkdir(parents=True, exist_ok=False)
    tokenizer = get_tokenizer(args.tokenizer)
    if tokenizer.vocab_size < 100000:
        raise ValueError("This workload requires the HY4 tokenizer with >=100000 tokens")
    rng = random.Random(args.seed)
    prefix = [rng.randrange(1000, 100000) for _ in range(PREFIX_LEN)]
    write_json(args.output_dir / "metadata.json", {
        "base_url": args.base_url, "model": args.model, "tokenizer": args.tokenizer,
        "input_tokens": INPUT_LEN, "output_tokens": OUTPUT_LEN,
        "prefix_tokens": PREFIX_LEN, "concurrency": args.concurrency, "seed": args.seed,
        "prefix_sha256": hashlib.sha256(json.dumps(prefix).encode()).hexdigest(),
        "temperature": 0.6, "top_p": 0.95, "ignore_eos": True,
    })
    async with aiohttp.ClientSession(trust_env=False) as session:
        async with session.get(args.base_url + "/v1/models", timeout=30) as response:
            response.raise_for_status()
            models = (await response.json())["data"]
        if not any(m["id"] == args.model and m["max_model_len"] >= INPUT_LEN + OUTPUT_LEN
                   for m in models):
            raise RuntimeError("Unexpected model or insufficient server max_model_len")
        await run_stage(args, session, tokenizer, "prime", 1,
                        make_requests(prefix, args.seed + 10000, 2, 1))
        rows = []
        for concurrency in args.concurrency:
            seed = args.seed + concurrency * 100000
            await run_stage(args, session, tokenizer, f"c{concurrency}_warmup", concurrency,
                            make_requests(prefix, seed, concurrency, OUTPUT_LEN))
            rows.append(await run_stage(
                args, session, tokenizer, f"c{concurrency}_measure", concurrency,
                make_requests(prefix, seed + 50000, 4 * concurrency, OUTPUT_LEN),
            ))
            write_json(args.output_dir / "summary.json", rows)
            with (args.output_dir / "summary.csv").open("w", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
        async with session.get(args.base_url + "/health", timeout=30) as response:
            response.raise_for_status()
        write_json(args.output_dir / "complete.json", {"health": response.status})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    parser.add_argument("--model", default="hy4-flash-int4-w4a8")
    parser.add_argument("--tokenizer", required=True)
    parser.add_argument("--concurrency", type=int, nargs="+", default=[1, 4, 8, 16])
    parser.add_argument("--seed", type=int, default=2026120201)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    if any(c <= 0 for c in args.concurrency) or len(set(args.concurrency)) != len(args.concurrency):
        parser.error("concurrency values must be positive and unique")
    asyncio.run(main(args))

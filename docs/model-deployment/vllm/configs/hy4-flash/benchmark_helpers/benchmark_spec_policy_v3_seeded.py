"""Seeded DFly comparison; new input/response contract needs a fresh baseline."""

import argparse
import asyncio
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import random
import time

import benchmark_latency as frozen


BASE_COUNTERS = (
    'vllm:prefix_cache_queries_total', 'vllm:prefix_cache_hits_total',
    'vllm:num_preemptions_total',
)
SPEC_COUNTERS = (
    'vllm:spec_decode_num_drafts_total',
    'vllm:spec_decode_num_draft_tokens_total',
    'vllm:spec_decode_num_accepted_tokens_total',
)
GAUGES = ('vllm:num_requests_running', 'vllm:num_requests_waiting')


def metric_snapshot(families, policy):
    wanted = set(BASE_COUNTERS + SPEC_COUNTERS + GAUGES)
    values = {}
    for family in families:
        for sample in family.samples:
            if sample.name not in wanted:
                continue
            if not math.isfinite(sample.value) or sample.value < 0:
                raise RuntimeError('Non-finite or negative server counter/gauge')
            values[sample.name] = values.get(sample.name, 0.0) + sample.value
    required = set(BASE_COUNTERS + GAUGES)
    if policy == 'dfly':
        required.update(SPEC_COUNTERS)
    elif policy != 'none':
        raise ValueError('Unknown speculative policy')
    if required - values.keys() or not all(math.isfinite(value) for value in values.values()):
        raise RuntimeError('Missing required or non-finite server metrics')
    present = set(SPEC_COUNTERS) & values.keys()
    if policy == 'none' and present and (
            present != set(SPEC_COUNTERS) or any(values[key] != 0 for key in present)):
        raise RuntimeError('Unexpected speculative metrics for target-only service')
    return {'values': values, 'absent_optional_metrics': sorted(set(SPEC_COUNTERS) - values.keys())}


def counter_deltas(before, after, policy):
    if before['absent_optional_metrics'] != after['absent_optional_metrics']:
        raise RuntimeError('Metric presence changed during a stage')
    old, new = before['values'], after['values']
    if old.keys() != new.keys():
        raise RuntimeError('Metric series changed during a stage')
    deltas = {key: new[key] - old[key] for key in BASE_COUNTERS + SPEC_COUNTERS if key in old}
    if not all(math.isfinite(value) and value >= 0 for value in deltas.values()):
        raise RuntimeError('Non-finite counter delta or service reset')
    acceptance = None
    if policy == 'dfly':
        steps, proposed, accepted = (deltas[key] for key in SPEC_COUNTERS)
        if accepted > proposed or proposed > steps * 5:
            raise RuntimeError('Inconsistent DFly counters')
        acceptance = 1 + accepted / steps if steps else None
    return deltas, acceptance


def require_policy(config, policy):
    if policy not in ('none', 'dfly'):
        raise ValueError('Unknown speculative policy')
    spec = config['speculative_config']
    if policy == 'none':
        if spec is not None:
            raise RuntimeError('Target-only requested but speculative decoding is active')
    elif not (isinstance(spec, dict) and spec['method'] == 'dfly'
              and spec['num_speculative_tokens'] == 5):
        raise RuntimeError('DFly5 comparison requires the actual DFly5 configuration')
    if config['observability_config']['per_request_spec_decode_metrics'] != 'none':
        raise RuntimeError('Diagnostic per-request metrics must be disabled for timing')
    return spec


async def main(args):
    import aiohttp
    from prometheus_client.parser import text_string_to_metric_families
    from vllm.benchmarks.serve import TaskType, benchmark
    from vllm.tokenizers import get_tokenizer

    module = importlib.util.spec_from_file_location('hy4_policy_helpers', frozen.RECIPE)
    helpers = importlib.util.module_from_spec(module)
    module.loader.exec_module(helpers)
    assert tuple(helpers.COUNTERS) == BASE_COUNTERS + SPEC_COUNTERS
    assert tuple(helpers.GAUGES) == GAUGES
    helpers.INPUT_LEN, helpers.OUTPUT_LEN, helpers.PREFIX_LEN = 61440, 6144, 52224
    args.output_dir.mkdir(parents=True, exist_ok=False)
    args.base_url = args.base_url.rstrip('/')
    tokenizer = get_tokenizer('/model')
    if tokenizer.vocab_size < 100000:
        raise RuntimeError('Unexpected HY4 tokenizer vocabulary')
    rng = random.Random(args.seed)
    prefix = [rng.randrange(1000, 100000) for _ in range(helpers.PREFIX_LEN)]
    async with aiohttp.ClientSession(trust_env=False) as session:
        async def config():
            async with session.get(args.base_url + '/server_info?config_format=json', timeout=60) as response:
                response.raise_for_status()
                result = (await response.json())['vllm_config']
            require_policy(result, args.spec_policy)
            return result

        async def snapshot():
            async with session.get(args.base_url + '/metrics', timeout=30) as response:
                response.raise_for_status()
                body = await response.text()
            return metric_snapshot(text_string_to_metric_families(body), args.spec_policy)

        initial = await config()
        async with session.get(args.base_url + '/v1/models', timeout=30) as response:
            response.raise_for_status()
            models = (await response.json())['data']
        if not any(model['id'] == 'hy4-flash-int4-w4a8'
                   and model['max_model_len'] >= 61440 + 6144 for model in models):
            raise RuntimeError('Unexpected model or insufficient context length')
        helpers.write_json(args.output_dir / 'metadata.json', {
            'started_unix': time.time(), 'base_url': args.base_url,
            'input_tokens': 61440, 'output_tokens': 6144, 'prefix_tokens': 52224,
            'seed': args.seed, 'generation_seed': args.generation_seed,
            'generation_parameters': {'temperature': 0.6, 'top_p': 0.95,
                                      'seed': args.generation_seed},
            'concurrency': args.concurrency,
            'requests_per_concurrency': args.requests_per_concurrency,
            'request_rate': 'inf', 'ttft_limit_ms': 10000, 'profile': 'none',
            'spec_policy': args.spec_policy, 'actual_speculative_config': initial['speculative_config'],
            'driver_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'helper_sha256': hashlib.sha256(frozen.RECIPE.read_bytes()).hexdigest(),
            'summary_source_sha256': hashlib.sha256(Path(frozen.__file__).read_bytes()).hexdigest(),
            'purpose': 'Fixed per-request sampling seed; requires a fresh seeded baseline.',
            'limitations': ['Closed-loop synthetic requests; customer SLA remains unconfirmed.',
                            'Absent target-only speculative counters are recorded, never fabricated.'],
        })

        async def stage(label, concurrency, requests):
            await config()
            before = await snapshot()
            if any(before['values'][key] for key in GAUGES):
                raise RuntimeError('Owned service is busy')
            print(f'START {label}: concurrency={concurrency}, requests={len(requests)}', flush=True)
            result = await asyncio.wait_for(benchmark(
                task_type=TaskType.GENERATION, endpoint_type='vllm',
                api_url=args.base_url + '/v1/completions', base_url=args.base_url,
                model_id='hy4-flash-int4-w4a8', model_name='hy4-flash-int4-w4a8',
                tokenizer=tokenizer, input_requests=requests, logprobs=None,
                request_rate=float('inf'), burstiness=1.0, disable_tqdm=True,
                num_warmups=0, profile=False,
                selected_percentile_metrics=['ttft', 'tpot', 'itl', 'e2el'],
                selected_percentiles=[50, 90, 95, 99], ignore_eos=True,
                goodput_config_dict=None, max_concurrency=concurrency,
                lora_modules=None, extra_headers=None,
                extra_body={'temperature': 0.6, 'top_p': 0.95, 'seed': args.generation_seed},
                ready_check_timeout_sec=0,
            ), timeout=1800)
            after = await snapshot()
            await config()
            deltas, acceptance = counter_deltas(before, after, args.spec_policy)
            queries, hits = (deltas[key] for key in BASE_COUNTERS[:2])
            hit_pct = 100 * hits / queries if queries else None
            valid = (result['completed'] == len(requests) and result['failed'] == 0
                     and result['input_lens'] == [61440] * len(requests)
                     and result['output_lens'] == [requests[0].expected_output_len] * len(requests))
            if label.endswith('measure'):
                valid = valid and hit_pct is not None and abs(hit_pct - 85) <= 0.1
            record = {'stage': label, 'concurrency': concurrency, 'valid': valid,
                      'benchmark': result, 'metrics_before': before, 'metrics_after': after,
                      'counter_deltas': deltas, 'prefix_hit_pct': hit_pct,
                      'preemptions': deltas[BASE_COUNTERS[2]],
                      'spec_acceptance_length': acceptance, 'spec_policy': args.spec_policy}
            helpers.write_json(args.output_dir / (label + '.json'), record)
            if not valid:
                raise RuntimeError('Invalid requests, lengths or prefix hits: ' + label)
            if label.endswith('measure'):
                row = {'concurrency': concurrency, 'requests': len(requests),
                       **frozen.summarize(result, 10000), 'prefix_hit_pct': hit_pct,
                       'preemptions': record['preemptions'], 'spec_acceptance_length': acceptance}
                print('MEASURE ' + json.dumps(row, allow_nan=False), flush=True)
                return row

        await stage('prime', 1, helpers.make_requests(prefix, args.seed + 10000, 2, 1))
        rows = []
        for concurrency in args.concurrency:
            seed = args.seed + concurrency * 100000
            await stage(f'c{concurrency}_warmup', concurrency,
                        helpers.make_requests(prefix, seed, concurrency, 64))
            rows.append(await stage(f'c{concurrency}_measure', concurrency,
                        helpers.make_requests(prefix, seed + 50000,
                            args.requests_per_concurrency * concurrency, 6144)))
            helpers.write_json(args.output_dir / 'summary.json', rows)
        async with session.get(args.base_url + '/health', timeout=30) as response:
            response.raise_for_status()
        helpers.write_json(args.output_dir / 'complete.json', {'finished_unix': time.time()})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', default='http://127.0.0.1:18081')
    parser.add_argument('--spec-policy', required=True, choices=('dfly', 'none'))
    parser.add_argument('--concurrency', type=int, nargs='+', default=[1, 2, 4, 8])
    parser.add_argument('--requests-per-concurrency', type=int, default=8)
    parser.add_argument('--seed', type=int, default=2026120412)
    parser.add_argument('--generation-seed', type=int, required=True)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    if (not 0 <= args.generation_seed < 2 ** 63
            or args.requests_per_concurrency <= 0 or any(value <= 0 for value in args.concurrency)
            or len(set(args.concurrency)) != len(args.concurrency)):
        parser.error('Invalid request counts or concurrency')
    asyncio.run(main(args))

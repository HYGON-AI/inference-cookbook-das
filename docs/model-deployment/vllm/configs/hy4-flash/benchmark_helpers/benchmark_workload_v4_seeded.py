"""Parameterized seeded workloads; establish a fresh baseline for this driver."""

import argparse
import asyncio
from dataclasses import replace
from decimal import Decimal, ROUND_HALF_UP
import hashlib
import importlib.util
import inspect
import json
import math
from pathlib import Path
import random
import time

import benchmark_latency as frozen
from benchmark_spec_policy_v3_seeded import (
    BASE_COUNTERS, GAUGES, counter_deltas, metric_snapshot, require_policy,
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                                     allow_nan=False).encode()).hexdigest()


def prefix_contract(input_len, block_size, prefix_tokens=None, hit_rate=None):
    if input_len <= 0 or type(block_size) is not int or block_size <= 0:
        raise ValueError('Invalid input length or actual cache block size')
    if (prefix_tokens is None) == (hit_rate is None):
        raise ValueError('Specify either prefix tokens or requested hit rate')
    if hit_rate is not None:
        if not math.isfinite(hit_rate) or not 0 <= hit_rate < 1:
            raise ValueError('Requested hit rate must be finite and in [0, 1)')
        blocks = (Decimal(str(hit_rate)) * input_len / block_size).to_integral_value(
            rounding=ROUND_HALF_UP)
        prefix_tokens = int(blocks) * block_size
    if (type(prefix_tokens) is not int or not 0 <= prefix_tokens < input_len
            or prefix_tokens % block_size):
        raise ValueError('Prefix must be cache-block aligned and shorter than input')
    return {'prefix_tokens': prefix_tokens, 'cache_block_size': block_size,
            'requested_prefix_hit_rate': hit_rate,
            'expected_prefix_hit_pct': 100 * prefix_tokens / input_len,
            'rounding': 'nearest cache block; half up' if hit_rate is not None else 'explicit'}


def bind_sampling(requests, generation_seed, merge_overrides):
    parameters = {'temperature': 0.6, 'top_p': 0.95, 'seed': generation_seed}
    bound = [replace(request, request_overrides=dict(parameters)) for request in requests]
    manifest = []
    for request in bound:
        actual = merge_overrides(parameters, request.request_overrides)
        if actual != parameters:
            raise RuntimeError('Actual Core override merge changed sampling parameters')
        manifest.append({'request_id': request.request_id,
                         'prompt_sha256': digest(request.prompt),
                         'input_tokens': request.prompt_len,
                         'output_tokens': request.expected_output_len,
                         'effective_sampling': actual})
    return bound, manifest


def selected_config(config):
    fields = {
        'model_config': ('model', 'dtype', 'max_model_len'),
        'parallel_config': ('tensor_parallel_size', 'data_parallel_size',
                            'pipeline_parallel_size', 'prefill_context_parallel_size',
                            'decode_context_parallel_size', 'enable_expert_parallel'),
        'cache_config': ('block_size', 'kv_cache_memory_bytes', 'cache_dtype',
                         'enable_prefix_caching'),
        'scheduler_config': ('max_num_seqs', 'max_num_batched_tokens'),
    }
    return {**{section: {key: config[section].get(key) for key in keys}
               for section, keys in fields.items()},
            'speculative_config': config['speculative_config']}


def json_safe(value):
    if isinstance(value, float) and not math.isfinite(value):
        return {'nonfinite_float': repr(value)}
    if isinstance(value, dict):
        return {key: json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(item) for item in value]
    return value


def validate_args(args):
    if (args.input_len <= 0 or args.output_len <= 1 or args.requests_per_concurrency <= 0
            or not 0 <= args.generation_seed < 2 ** 63
            or not args.concurrency or any(value <= 0 for value in args.concurrency)
            or len(set(args.concurrency)) != len(args.concurrency)
            or not math.isfinite(args.ttft_limit_ms) or args.ttft_limit_ms <= 0):
        raise ValueError('Invalid workload, seed, concurrency or latency limit')


async def main(args):
    import aiohttp
    from prometheus_client.parser import text_string_to_metric_families
    import vllm.benchmarks.lib.endpoint_request_func as endpoint
    from vllm.benchmarks.serve import TaskType, _merge_overrides, benchmark
    from vllm.tokenizers import get_tokenizer

    validate_args(args)
    module = importlib.util.spec_from_file_location('hy4_workload_helpers', frozen.RECIPE)
    helpers = importlib.util.module_from_spec(module)
    module.loader.exec_module(helpers)
    args.output_dir.mkdir(parents=True, exist_ok=False)
    args.base_url = args.base_url.rstrip('/')
    async with aiohttp.ClientSession(trust_env=False) as session:
        async def config():
            async with session.get(args.base_url + '/server_info?config_format=json',
                                   timeout=60) as response:
                response.raise_for_status()
                value = (await response.json())['vllm_config']
            require_policy(value, args.spec_policy)
            if value['cache_config']['enable_prefix_caching'] is not True:
                raise RuntimeError('Workload requires enabled prefix caching')
            selected = selected_config(value)
            if initial is not None and selected != initial:
                raise RuntimeError('Selected service configuration changed during workload')
            return selected

        async def snapshot():
            async with session.get(args.base_url + '/metrics', timeout=30) as response:
                response.raise_for_status()
                body = await response.text()
            return metric_snapshot(text_string_to_metric_families(body), args.spec_policy)

        initial = None
        initial = await config()
        prefix_info = prefix_contract(args.input_len, initial['cache_config']['block_size'],
                                      args.prefix_tokens, args.prefix_hit_rate)
        helpers.INPUT_LEN, helpers.OUTPUT_LEN = args.input_len, args.output_len
        helpers.PREFIX_LEN = prefix_info['prefix_tokens']
        rng = random.Random(args.seed)
        prefix = [rng.randrange(1000, 100000) for _ in range(helpers.PREFIX_LEN)]
        tokenizer = get_tokenizer(args.tokenizer)
        if tokenizer.vocab_size < 100000:
            raise RuntimeError('Unexpected tokenizer vocabulary')
        async with session.get(args.base_url + '/v1/models', timeout=30) as response:
            response.raise_for_status()
            models = (await response.json())['data']
        if not any(model['id'] == 'hy4-flash-int4-w4a8'
                   and model['max_model_len'] >= args.input_len + args.output_len
                   for model in models):
            raise RuntimeError('Unexpected model or insufficient context length')
        dependencies = [Path(__file__), Path(frozen.__file__), frozen.RECIPE,
                        Path(inspect.getfile(metric_snapshot)),
                        Path(inspect.getfile(_merge_overrides)), Path(endpoint.__file__)]
        helpers.write_json(args.output_dir / 'metadata.json', {
            'started_unix': time.time(), 'driver_contract': 'v4_explicit_request_seed',
            'base_url': args.base_url, 'input_tokens': args.input_len,
            'output_tokens': args.output_len, **prefix_info,
            'seed': args.seed, 'generation_seed': args.generation_seed,
            'generation_parameters': {'temperature': 0.6, 'top_p': 0.95,
                                      'seed': args.generation_seed},
            'prefix_sha256': digest(prefix), 'service_config': initial,
            'concurrency': args.concurrency, 'requests_per_concurrency': args.requests_per_concurrency,
            'request_rate': 'inf', 'ttft_limit_ms': args.ttft_limit_ms, 'profile': 'none',
            'spec_policy': args.spec_policy,
            'dependency_sha256': {str(path): hashlib.sha256(path.read_bytes()).hexdigest()
                                  for path in dependencies},
            'limitations': ['New contract: do not pool with V3 or historical timings.',
                            'Closed-loop synthetic workload; not production P99 capacity.',
                            'Requested hit rate is rounded explicitly; measured hits are validated.'],
        })

        async def stage(label, concurrency, seed, count, output_len):
            requests, manifest = bind_sampling(
                helpers.make_requests(prefix, seed, count, output_len),
                args.generation_seed, _merge_overrides)
            helpers.write_json(args.output_dir / (label + '_requests.json'), manifest)
            await config()
            before = await snapshot()
            if any(before['values'][key] for key in GAUGES):
                raise RuntimeError('Owned service is busy')
            print(f'START {label}: concurrency={concurrency}, requests={count}', flush=True)
            try:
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
            except Exception as error:
                helpers.write_json(args.output_dir / (label + '_error.json'), {
                    'error_type': type(error).__name__, 'message': str(error),
                    'requests_manifest_sha256': digest(manifest), 'metrics_before': before})
                raise
            helpers.write_json(args.output_dir / (label + '_benchmark_raw.json'), json_safe(result))
            after = await snapshot()
            await config()
            deltas, acceptance = counter_deltas(before, after, args.spec_policy)
            queries, hits = (deltas[key] for key in BASE_COUNTERS[:2])
            hit_pct = 100 * hits / queries if queries else None
            valid = (result['completed'] == count and result['failed'] == 0
                     and result['input_lens'] == [args.input_len] * count
                     and result['output_lens'] == [output_len] * count)
            if label.endswith('measure'):
                valid = (valid and queries == args.input_len * count and hit_pct is not None
                         and abs(hit_pct - prefix_info['expected_prefix_hit_pct']) <= 0.1)
            summary, validation_error = None, None
            if label.endswith('measure'):
                try:
                    summary = frozen.summarize(result, args.ttft_limit_ms)
                except (KeyError, TypeError, ValueError, RuntimeError) as error:
                    valid, validation_error = False, str(error)
            record = {'stage': label, 'concurrency': concurrency, 'valid': valid,
                      'benchmark': result, 'metrics_before': before, 'metrics_after': after,
                      'counter_deltas': deltas, 'prefix_hit_pct': hit_pct, **prefix_info,
                      'preemptions': deltas[BASE_COUNTERS[2]],
                      'spec_acceptance_length': acceptance,
                      'requests_manifest_sha256': digest(manifest),
                      'summary_validation_error': validation_error}
            helpers.write_json(args.output_dir / (label + '.json'), json_safe(record))
            if not valid:
                raise RuntimeError('Invalid requests, lengths or prefix hits: ' + label)
            if label.endswith('measure'):
                row = {'concurrency': concurrency, 'requests': count,
                       **summary,
                       'prefix_hit_pct': hit_pct, **prefix_info,
                       'preemptions': record['preemptions'], 'spec_acceptance_length': acceptance}
                print('MEASURE ' + json.dumps(row, allow_nan=False), flush=True)
                return row

        await stage('prime', 1, args.seed + 10000, 2, 1)
        rows = []
        for concurrency in args.concurrency:
            seed = args.seed + concurrency * 100000
            await stage(f'c{concurrency}_warmup', concurrency, seed, concurrency,
                        min(args.output_len, 64))
            rows.append(await stage(f'c{concurrency}_measure', concurrency, seed + 50000,
                                    args.requests_per_concurrency * concurrency, args.output_len))
            helpers.write_json(args.output_dir / 'summary.json', rows)
        async with session.get(args.base_url + '/health', timeout=30) as response:
            response.raise_for_status()
        helpers.write_json(args.output_dir / 'complete.json', {'finished_unix': time.time()})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', default='http://127.0.0.1:18081')
    parser.add_argument('--tokenizer', default='/model')
    parser.add_argument('--spec-policy', required=True, choices=('dfly', 'none'))
    parser.add_argument('--input-len', type=int, required=True)
    parser.add_argument('--output-len', type=int, required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--prefix-tokens', type=int)
    group.add_argument('--prefix-hit-rate', type=float)
    parser.add_argument('--concurrency', type=int, nargs='+', default=[1, 2, 4, 8, 16])
    parser.add_argument('--requests-per-concurrency', type=int, default=2)
    parser.add_argument('--seed', type=int, default=2026120412)
    parser.add_argument('--generation-seed', type=int, required=True)
    parser.add_argument('--ttft-limit-ms', type=float, default=10000)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    try:
        validate_args(args)
    except ValueError as error:
        parser.error(str(error))
    asyncio.run(main(args))

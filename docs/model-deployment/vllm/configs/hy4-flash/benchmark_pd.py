"""Full-output warmup with the native proxy's producer-DP routing contract."""

import argparse
import asyncio
import hashlib
import importlib.util
import inspect
import json
import math
from pathlib import Path
import random
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent / 'benchmark_helpers'))
import benchmark_workload_v4_seeded as frozen
from benchmark_spec_policy_v3_seeded import BASE_COUNTERS, GAUGES, SPEC_COUNTERS, counter_deltas, metric_snapshot
from pd_route_metrics import request_deltas, request_snapshot
from pd_native_route_contract_20261214 import completion_counts_match


def role_spec_policy(args, role):
    if role.startswith('prefill') and args.prefill_spec_policy is not None:
        return args.prefill_spec_policy
    return args.spec_policy


def selected_role_config(config):
    selected = json.loads(json.dumps({
        **frozen.selected_config(config),
        **{key: config[key] for key in ('kv_transfer_config', 'compilation_config',
                                      'kernel_config', 'additional_config')},
    }))
    # SO_REUSEPORT can select another API process with its own draft identities.
    speculative = selected.get('speculative_config') or {}
    for name in ('draft_parallel_config', 'target_parallel_config'):
        parallel = speculative.get(name)
        if parallel:
            for key in ('_api_process_rank', 'data_parallel_master_port',
                        '_data_parallel_master_port_list'):
                parallel.pop(key, None)
    draft = speculative.get('draft_model_config') or {}
    overrides = draft.get('hf_overrides')
    if isinstance(overrides, str):
        draft['hf_overrides'] = re.sub(
            r'(<function _copy_derived_dfly_config) at 0x[0-9a-f]+>', r'\1>', overrides)
    return selected


def participating_gpus(configs):
    total = 0
    for config in configs.values():
        parallel = config['parallel_config']
        count = 1
        # EP shares the TP/DP ranks; DCP is contained within TP.
        for name in ('tensor_parallel_size', 'pipeline_parallel_size',
                     'data_parallel_size', 'prefill_context_parallel_size'):
            size = parallel.get(name, 1)
            if type(size) is not int or size < 1:
                raise ValueError('Invalid GPU topology dimension: ' + name)
            count *= size
        total += count
    return total


def mooncake_counters(families):
    values = {}
    for family in families:
        for sample in family.samples:
            if (sample.name.startswith('vllm:mooncake_')
                    and not sample.name.endswith(('_created', '_bucket'))):
                if not math.isfinite(sample.value) or sample.value < 0:
                    raise ValueError('Invalid native transfer counter')
                values[sample.name] = values.get(sample.name, 0) + sample.value
    return values


def transfer_deltas(before, after):
    keys = before.keys() | after.keys()
    result = {key: after.get(key, 0) - before.get(key, 0) for key in keys}
    if any(not math.isfinite(value) or value < 0 for value in result.values()):
        raise ValueError('Transfer counter reset or non-finite delta')
    for name in ('num_failed_transfers', 'num_failed_recvs', 'num_kv_expired_reqs'):
        if result.get('vllm:mooncake_' + name + '_total') != 0:
            raise ValueError('Native transfer error or missing error counter: ' + name)
    return result


def aggregate_decode_spec(deltas, roles, policy):
    if policy == 'none':
        # Absent optional counters remain absent in the observed snapshots.
        if any(value != 0 for role in roles for key, value in deltas[role].items()
               if key in SPEC_COUNTERS):
            raise ValueError('Unexpected speculative activity on target-only decode')
        return None, None
    if policy != 'dfly':
        raise ValueError('Unknown speculative policy')
    sums = {key: sum(deltas[role][key] for role in roles) for key in SPEC_COUNTERS}
    steps, proposed, accepted = (sums[key] for key in SPEC_COUNTERS)
    if accepted > proposed or proposed > 5 * steps:
        raise ValueError('Inconsistent aggregated decoder counters')
    return sums, 1 + accepted / steps if steps else None


def maas_summary(result, input_len, physical_nodes, ttft_limit_ms,
                 diagnostic_short_screen=False):
    summary = frozen.frozen.summarize(result, ttft_limit_ms)
    p90 = float(result['p90_ttft_ms'])
    tpot_p90 = float(result['p90_tpot_ms'])
    if (not all(math.isfinite(value) and value >= 0 for value in (p90, tpot_p90))
            or physical_nodes not in (1, 2, 3, 4)):
        raise ValueError('Invalid MaaS percentile or physical resource count')
    summary.update({
        'p90_ttft_ms': p90, 'p90_tpot_ms': tpot_p90, 'physical_nodes': physical_nodes,
        'output_tpm_per_node': 60 * summary['output_token_s'] / physical_nodes,
        'logical_input_output_tpm_per_node': 60 * (
            summary['request_qps'] * input_len + summary['output_token_s']) / physical_nodes,
        'maas_sla_mean_tpot': p90 < ttft_limit_ms and summary['mean_tpot_ms'] < 40,
        'maas_sla_p99_tpot': p90 < ttft_limit_ms and summary['p99_tpot_ms'] < 40,
        'maas_sla_both_tpot': (p90 < ttft_limit_ms and summary['mean_tpot_ms'] < 40
                               and summary['p99_tpot_ms'] < 40),
        'maas_sla_p90_tpot': p90 < ttft_limit_ms and tpot_p90 < 40,
        'maas_sla_customer': p90 < ttft_limit_ms and tpot_p90 < 40,
        'customer_sla_rule': 'TTFT P90 < configured limit AND TPOT P90 < 40ms',
        'non_p90_sla_fields_are_legacy_diagnostics': True,
    })
    if diagnostic_short_screen:
        for name in ('maas_sla_mean_tpot', 'maas_sla_p99_tpot', 'maas_sla_both_tpot',
                     'maas_sla_p90_tpot', 'maas_sla_customer'):
            summary[name] = None
        summary.update({'diagnostic_short_screen': True, 'customer_sla_qualified': False})
    return summary


def validate_resource_map(resources, endpoints, configs, physical_nodes):
    if set(resources) != set(endpoints):
        raise ValueError('Resource map must cover every observed role exactly once')
    occupied = set()
    nodes = set()
    for role, item in resources.items():
        if item['url'].rstrip('/') != endpoints[role]:
            raise ValueError('Resource endpoint differs: ' + role)
        node, devices = item['physical_node'], item['gpu_ids']
        if not isinstance(node, str) or not node or not isinstance(devices, list) or not devices:
            raise ValueError('Declare the physical host and all allocated GPU IDs: ' + role)
        if any(type(device) is not int or device < 0 for device in devices):
            raise ValueError('Invalid GPU ID: ' + role)
        allocated = {(node, device) for device in devices}
        if len(allocated) != len(devices) or occupied & allocated:
            raise ValueError('Repeated or overlapping role GPUs: ' + role)
        if participating_gpus({role: configs[role]}) != len(devices):
            raise ValueError('GPU map differs from actual role topology: ' + role)
        occupied.update(allocated)
        nodes.add(node)
    if len(nodes) != physical_nodes:
        raise ValueError('Physical-node denominator differs from the allocated hosts')
    return len(occupied)


async def main(args):
    import aiohttp
    from prometheus_client.parser import text_string_to_metric_families
    import vllm.benchmarks.lib.endpoint_request_func as endpoint
    from vllm.benchmarks.serve import TaskType, _merge_overrides, benchmark
    from vllm.tokenizers import get_tokenizer

    frozen.validate_args(args)
    if args.diagnostic_short_screen and (args.input_len, args.output_len) != (61440, 128):
        raise ValueError('The diagnostic short screen is defined only for 61440/128')
    if not 1800 <= args.stage_timeout <= 14400:
        raise ValueError('Invalid declared benchmark stage timeout')
    args.output_dir.mkdir(parents=True, exist_ok=False)
    module = importlib.util.spec_from_file_location('hy4_workload_helpers', frozen.frozen.RECIPE)
    helpers = importlib.util.module_from_spec(module)
    module.loader.exec_module(helpers)
    write = lambda name, value: helpers.write_json(args.output_dir / name, frozen.json_safe(value))
    endpoints = {'prefill': args.prefill_url.rstrip('/'), 'decode': args.decode_url.rstrip('/')}
    if args.extra_decode_url:
        endpoints['decode_extra'] = args.extra_decode_url.rstrip('/')
    if args.extra_prefill_url:
        endpoints['prefill_extra'] = args.extra_prefill_url.rstrip('/')
    if len(set(endpoints.values())) != len(endpoints):
        raise ValueError('Every observed role must have a distinct endpoint')
    decode_roles = [role for role in endpoints if role.startswith('decode')]
    prefill_roles = [role for role in endpoints if role.startswith('prefill')]
    base = args.base_url.rstrip('/')
    config_snapshots = []
    async with aiohttp.ClientSession(trust_env=False) as session:
        async def get_json(url):
            async with session.get(url, timeout=120) as response:
                response.raise_for_status()
                return await response.json()

        async def configs():
            selected, observed = {}, {}
            for role, url in endpoints.items():
                config = (await get_json(url + '/server_info?config_format=json'))['vllm_config']
                observed[role] = config
                frozen.require_policy(config, role_spec_policy(args, role))
                if config['profiler_config']['profiler'] is not None:
                    raise ValueError('Disable the configured profiler before timing: ' + role)
                if config['cache_config']['enable_prefix_caching'] is not True:
                    raise ValueError('APC disabled on ' + role)
                transfer = config['kv_transfer_config']
                expected = 'kv_producer' if role in prefill_roles else 'kv_consumer'
                if transfer['kv_role'] != expected or transfer['kv_connector'] != 'MooncakeConnector':
                    raise ValueError('Unexpected connector role: ' + role)
                selected[role] = selected_role_config(config)
            name = 'role_configs_snapshot_%03d.json' % len(config_snapshots)
            write(name, observed)
            config_snapshots.append(name)
            if initial is not None and selected != initial:
                raise ValueError('Role configuration changed during the workload')
            return selected

        async def snapshot(label):
            result = {}
            for role, url in endpoints.items():
                async with session.get(url + '/metrics', timeout=30) as response:
                    response.raise_for_status()
                    body = await response.text()
                (args.output_dir / (label + '_' + role + '_metrics.txt')).write_text(body)
                families = list(text_string_to_metric_families(body))
                result[role] = {'service': metric_snapshot(families, role_spec_policy(args, role)),
                                'requests': request_snapshot(families),
                                'mooncake': mooncake_counters(families)}
            return result

        def idle(value):
            return all(value[role]['service']['values'][key] == 0
                       for role in endpoints for key in GAUGES)

        initial = None
        initial = await configs()
        resource_blob = args.resource_map.read_bytes()
        resources = json.loads(resource_blob)
        allocated_gpus = validate_resource_map(resources, endpoints, initial, args.physical_nodes)
        prefill_dp = sum(initial[role]['parallel_config']['data_parallel_size']
                         for role in prefill_roles)
        prime_concurrency = prefill_dp if args.parallel_prime else 1
        blocks = {value['cache_config']['block_size'] for value in initial.values()}
        if len(blocks) != 1:
            raise ValueError('Different P/D cache blocks require an explicit prefix contract')
        prefix_info = frozen.prefix_contract(args.input_len, blocks.pop(), args.prefix_tokens,
                                             args.prefix_hit_rate)
        helpers.INPUT_LEN, helpers.OUTPUT_LEN = args.input_len, args.output_len
        helpers.PREFIX_LEN = prefix_info['prefix_tokens']
        rng = random.Random(args.seed)
        prefix = [rng.randrange(1000, 100000) for _ in range(helpers.PREFIX_LEN)]
        reference = None
        if args.reference_dir:
            reference = json.loads((args.reference_dir / 'metadata.json').read_text())
            expected = {'input_tokens': args.input_len, 'output_tokens': args.output_len,
                        'prefix_tokens': helpers.PREFIX_LEN, 'seed': args.seed,
                        'generation_seed': args.generation_seed, 'prefix_sha256': frozen.digest(prefix),
                        'generation_parameters': {'temperature': 0.6, 'top_p': 0.95,
                                                  'seed': args.generation_seed},
                        'driver_contract': 'v5_parallel_pd_explicit_request_seed', 'profile': 'none'}
            if any(reference[key] != value for key, value in expected.items()):
                raise ValueError('Reference request contract differs')
        tokenizer = get_tokenizer(args.tokenizer)
        models = (await get_json(base + '/v1/models'))['data']
        if tokenizer.vocab_size < 100000 or not any(
                model['id'] == 'hy4-flash-int4-w4a8'
                and model['max_model_len'] >= args.input_len + args.output_len for model in models):
            raise ValueError('Unexpected tokenizer/model or insufficient context')
        dependencies = [Path(__file__), Path(frozen.__file__), Path(frozen.frozen.__file__),
                        frozen.frozen.RECIPE, Path(inspect.getfile(metric_snapshot)),
                        Path(inspect.getfile(request_snapshot)),
                        Path(inspect.getfile(_merge_overrides)), Path(endpoint.__file__),
                        Path(inspect.getfile(completion_counts_match))]
        write('metadata.json', {'started_unix': time.time(),
            'driver_contract': 'v5_parallel_pd_explicit_request_seed',
            'transport_contract': 'pd_parallel_native_v5',
            'base_url': base, 'control_urls': endpoints,
            'decode_roles': decode_roles,
            'prefill_roles': prefill_roles,
            'input_tokens': args.input_len, 'output_tokens': args.output_len, **prefix_info,
            'diagnostic_short_screen': args.diagnostic_short_screen,
            'prime_concurrency': prime_concurrency,
            'prime_requests': 2 * prefill_dp,
            'customer_sla_qualified': False,
            'seed': args.seed, 'generation_seed': args.generation_seed,
            'generation_parameters': {'temperature': 0.6, 'top_p': 0.95, 'seed': args.generation_seed},
            'prefix_sha256': frozen.digest(prefix), 'service_config': initial,
            'concurrency': args.concurrency, 'requests_per_concurrency': args.requests_per_concurrency,
            'stage_timeout_seconds': args.stage_timeout,
            'physical_nodes': args.physical_nodes,
            'participating_gpus': participating_gpus(initial),
            'resource_map': resources,
            'resource_map_sha256': hashlib.sha256(resource_blob).hexdigest(),
            'allocated_gpu_count': allocated_gpus,
            'balance_driver_contract': 'v6_explicit_physical_node_gpu_map',
            'completion_route_contract': 'v9_native_prefiller_cycle_DP_order',
            'partial_cycle_scope': 'Small request samples may touch only one of several P instances. '
                'Validate the actual DP-ordered cycle, not per-request P round robin; report observed counts.',
            'warmup_contract': {'version': 8, 'minimum_full_output_rounds': 2,
                'maximum_full_output_rounds': 3, 'requests_per_round': 'C',
                'output_tokens_per_request': args.output_len,
                'stability_rule': 'Adjacent round mean TTFT within max(15%,500ms) and mean TPOT within max(15%,2ms) is diagnostic only. Different generated sequences, DFly acceptance and queueing can vary after compilation has finished.',
                'latency_stability_is_admission_gate': False,
                'formal_request_manifests_unchanged': True},
            'tpm_denominator': 'All participating P+D physical nodes, including partly occupied nodes.',
            'logical_input_accounting': 'Includes APC-hit input; output-only TPM is recorded separately.',
            'request_rate': 'inf', 'ttft_limit_ms': args.ttft_limit_ms, 'profile': 'none',
            'spec_policy': args.spec_policy, 'reference_dir': str(args.reference_dir),
            'role_spec_policies': {role: role_spec_policy(args, role) for role in endpoints},
            'dependency_sha256': {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in dependencies},
            'limitations': ['Closed-loop synthetic workload; not production P99 capacity.',
                            'APC uses P counters, DFly uses D counters; retain both roles separately.',
                            'Logical input includes cached tokens. Count all participating P+D nodes.',
                            'Warmup latency stability alone does not prove compilation absence; retain round-level variance and inspect role logs separately.']})
        before_reset = await snapshot('before_reset')
        if not idle(before_reset):
            raise ValueError('P/D busy; do not reset caches or send benchmark traffic')
        resets = {}
        for role, url in endpoints.items():
            async with session.post(url + '/reset_prefix_cache', data=b'', timeout=60) as response:
                body = await response.json()
                resets[role] = {'http_status': response.status, 'body': body,
                                'finished_unix': time.time()}
            write('cache_reset.json', resets)
            if resets[role]['http_status'] != 200 or body != {'success': True}:
                raise ValueError('Idle cache reset rejected by ' + role)

        async def stage(label, concurrency, seed, count, output_len):
            requests, manifest = frozen.bind_sampling(
                helpers.make_requests(prefix, seed, count, output_len), args.generation_seed,
                _merge_overrides)
            reference_path = None if not args.reference_dir else args.reference_dir / (label + '_requests.json')
            if reference_path and reference_path.is_file():
                if manifest != json.loads(reference_path.read_text()):
                    raise ValueError('Generated requests differ from local V4 reference: ' + label)
            write(label + '_requests.json', manifest)
            await configs()
            before = await snapshot(label + '_before')
            if not idle(before):
                raise ValueError('P/D busy before ' + label)
            print(f'START {label}: concurrency={concurrency}, requests={count}', flush=True)
            try:
                result = await asyncio.wait_for(benchmark(
                    task_type=TaskType.GENERATION, endpoint_type='vllm',
                    api_url=base + '/v1/completions', base_url=base,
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
                ), timeout=args.stage_timeout)
            except Exception as error:
                write(label + '_error.json', {'error': repr(error), 'metrics_before': before,
                                              'requests_manifest_sha256': frozen.digest(manifest)})
                raise
            write(label + '_benchmark_raw.json', result)
            # Worker transfer statistics flush periodically, outside the timed requests.
            for attempt in range(30):
                after = await snapshot(label + '_after_' + str(attempt))
                deltas, transfers, request_counts = {}, {}, {}
                for role in endpoints:
                    deltas[role], _ = counter_deltas(
                        before[role]['service'], after[role]['service'], role_spec_policy(args, role))
                    transfers[role] = transfer_deltas(before[role]['mooncake'], after[role]['mooncake'])
                    request_counts[role] = request_deltas(before[role]['requests'], after[role]['requests'])
                completed = {role: value['values']['vllm:request_success_total']
                             for role, value in request_counts.items()}
                completed_expected = completion_counts_match(
                    completed, prefill_roles, decode_roles, initial, count)
                spec_sums, acceptance = aggregate_decode_spec(deltas, decode_roles, args.spec_policy)
                prefill_sums = {key: sum(deltas[role][key] for role in prefill_roles) for key in BASE_COUNTERS}
                queries, hits = (prefill_sums[key] for key in BASE_COUNTERS[:2])
                transferred_bytes = sum(transfers[role].get('vllm:mooncake_bytes_transferred_sum', 0)
                                        for role in prefill_roles)
                if (queries == args.input_len * count and idle(after) and completed_expected
                        and transferred_bytes > 0):
                    break
                await asyncio.sleep(1)
            hit_pct = 100 * hits / queries if queries else None
            preemptions = sum(value[BASE_COUNTERS[2]] for value in deltas.values())
            valid = (result['completed'] == count and result['failed'] == 0
                     and result['input_lens'] == [args.input_len] * count
                     and result['output_lens'] == [output_len] * count
                     and queries == args.input_len * count and idle(after) and completed_expected
                     and preemptions == 0
                     and transferred_bytes > 0)
            if label.endswith('measure'):
                valid = valid and hit_pct is not None and abs(hit_pct - prefix_info['expected_prefix_hit_pct']) <= 0.1
            summary = maas_summary(result, args.input_len, args.physical_nodes,
                                   args.ttft_limit_ms, args.diagnostic_short_screen
                                   ) if label.endswith('measure') else None
            record = {'stage': label, 'concurrency': concurrency, 'valid': valid,
                'benchmark': result, 'metrics_before': before, 'metrics_after': after,
                'role_counter_deltas': deltas, 'native_transfer_deltas': transfers,
                'role_request_deltas': request_counts, 'completed_requests_by_role': completed,
                'aggregate_decode_spec_counter_deltas': spec_sums,
                'aggregate_prefill_counter_deltas': prefill_sums,
                'prefix_hit_pct': hit_pct, **prefix_info,
                'prefix_metric_role': prefill_roles if args.extra_prefill_url else 'prefill',
                'preemptions': preemptions, 'spec_acceptance_length': acceptance,
                'spec_metric_role': decode_roles if args.extra_decode_url else 'decode',
                'requests_manifest_sha256': frozen.digest(manifest),
                'local_reference_manifest_equal': bool(reference_path and reference_path.is_file())}
            write(label + '.json', record)
            if not valid:
                raise ValueError('Invalid request lengths, P APC, transfer or queues: ' + label)
            if summary:
                row = {'concurrency': concurrency, 'requests': count, **summary,
                       'prefix_hit_pct': hit_pct, 'preemptions': preemptions,
                       'spec_acceptance_length': acceptance}
                print('MEASURE ' + json.dumps(row, allow_nan=False), flush=True)
                return row
            return record

        # The native proxy cycles through P DP engine IDs. Populate every P cache.
        await stage('prime', prime_concurrency, args.seed + 10000, 2 * prefill_dp, 1)
        rows = []
        for concurrency in args.concurrency:
            seed = args.seed + concurrency * 100000
            warmups = []
            for index in range(3):
                record = await stage(f'c{concurrency}_full_warmup_r{index + 1}', concurrency,
                    seed + index * 20000, concurrency, args.output_len)
                raw = record['benchmark']
                warmups.append({key: raw[key] for key in (
                    'duration', 'mean_ttft_ms', 'p90_ttft_ms', 'mean_tpot_ms', 'p99_tpot_ms')})
                stable = (len(warmups) >= 2 and all(
                    abs(warmups[-1][key] - warmups[-2][key])
                    <= max(0.15 * abs(warmups[-2][key]), floor)
                    for key, floor in (('mean_ttft_ms', 500), ('mean_tpot_ms', 2))))
                write(f'c{concurrency}_warmup_observations.json', {
                    'rounds': warmups, 'full_output_tokens': args.output_len,
                    'observed_adjacent_round_stability': stable,
                    'stability_is_operational_heuristic': True,
                    'latency_stability_is_admission_gate': False,
                    'production_variance_qualified': False})
                if stable:
                    break
            rows.append(await stage(f'c{concurrency}_measure', concurrency, seed + 50000,
                                    args.requests_per_concurrency * concurrency, args.output_len))
            write('summary.json', rows)
        await configs()
        async with session.get(base + '/health', timeout=30) as response:
            response.raise_for_status()
        write('complete.json', {'finished_unix': time.time()})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', required=True)
    parser.add_argument('--prefill-url', required=True)
    parser.add_argument('--decode-url', required=True)
    parser.add_argument('--extra-decode-url')
    parser.add_argument('--extra-prefill-url')
    parser.add_argument('--tokenizer', default='/model')
    parser.add_argument('--spec-policy', required=True, choices=('dfly', 'none'))
    parser.add_argument('--prefill-spec-policy', choices=('dfly', 'none'),
                        help='Explicit P policy; defaults to the decode policy for older runs.')
    parser.add_argument('--input-len', type=int, required=True)
    parser.add_argument('--output-len', type=int, required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--prefix-tokens', type=int)
    group.add_argument('--prefix-hit-rate', type=float)
    parser.add_argument('--concurrency', type=int, nargs='+', required=True)
    parser.add_argument('--requests-per-concurrency', type=int, default=2)
    parser.add_argument('--physical-nodes', type=int, choices=(1, 2, 3, 4), required=True,
                        help='Count every P+D physical node; independent instances can share a node.')
    parser.add_argument('--resource-map', type=Path, required=True,
                        help='Role to URL, physical_node and allocated gpu_ids JSON map.')
    parser.add_argument('--seed', type=int, required=True)
    parser.add_argument('--generation-seed', type=int, required=True)
    parser.add_argument('--stage-timeout', type=int, default=7200,
                        help='Declared wall timeout per prime/warmup/measure stage.')
    parser.add_argument('--ttft-limit-ms', type=float, default=10000)
    parser.add_argument('--reference-dir', type=Path)
    parser.add_argument('--diagnostic-short-screen', action='store_true')
    parser.add_argument('--parallel-prime', action='store_true',
                        help='Prime one request per P DP engine concurrently; excluded from timing rows.')
    parser.add_argument('--output-dir', type=Path, required=True)
    asyncio.run(main(parser.parse_args()))

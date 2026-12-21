"""Validate native request counters for independently observed PD endpoints."""

import math


REQUEST_COUNTERS = (
    'vllm:request_success_total', 'vllm:request_generation_tokens_count',
    'vllm:request_generation_tokens_sum', 'vllm:generation_tokens_total',
    'vllm:prompt_tokens_total',
)


def request_snapshot(families):
    values, reasons = {}, {}
    for family in families:
        for sample in family.samples:
            if sample.name not in REQUEST_COUNTERS:
                continue
            if not math.isfinite(sample.value) or sample.value < 0:
                raise ValueError('Invalid native request counter')
            values[sample.name] = values.get(sample.name, 0) + sample.value
            if sample.name == 'vllm:request_success_total':
                reason = sample.labels['finished_reason']
                reasons[reason] = reasons.get(reason, 0) + sample.value
    if set(values) != set(REQUEST_COUNTERS) or not {'abort', 'error'} <= reasons.keys():
        raise ValueError('Missing request or error counters')
    return {'values': values, 'finished_reasons': reasons}


def request_deltas(before, after):
    result = {}
    for group in ('values', 'finished_reasons'):
        old, new = before[group], after[group]
        if old.keys() != new.keys():
            raise ValueError('Request metric series changed')
        result[group] = {key: new[key] - old[key] for key in old}
        if any(not math.isfinite(value) or value < 0 for value in result[group].values()):
            raise ValueError('Request counter reset or invalid delta')
    if any(result['finished_reasons'][key] != 0 for key in ('abort', 'error')):
        raise ValueError('Native request aborted or errored')
    if result['values']['vllm:request_success_total'] != result['values']['vllm:request_generation_tokens_count']:
        raise ValueError('Request completion counters disagree')
    return result

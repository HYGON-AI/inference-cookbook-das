"""Check endpoint counts against the frozen proxy's DP-ordered P cycle."""

import math


def completion_counts_match(completed, prefill_roles, decode_roles, configs, count):
    if type(count) is not int or count < 1:
        raise ValueError('Expected a positive integer request count')
    if set(completed) != set(prefill_roles) | set(decode_roles):
        return False
    if any(type(value) not in (int, float) or not math.isfinite(value)
           or value < 0 or int(value) != value
           for value in completed.values()):
        return False
    if set(prefill_roles) & set(decode_roles):
        raise ValueError('Producer and consumer roles must be distinct')
    p_cycle = []
    for role in prefill_roles:
        size = configs[role]['parallel_config']['data_parallel_size']
        if type(size) is not int or size < 1:
            raise ValueError('Invalid producer DP size')
        p_cycle.extend([role] * size)

    def matches(roles, cycle):
        if not cycle or sum(completed[role] for role in roles) != count:
            return False
        full, remainder = divmod(count, len(cycle))
        base = {role: full * cycle.count(role) for role in roles}
        # The proxy cursor can start anywhere after separate functional/warmup calls.
        for start in range(len(cycle)):
            expected = dict(base)
            for offset in range(remainder):
                expected[cycle[(start + offset) % len(cycle)]] += 1
            if expected == {role: completed[role] for role in roles}:
                return True
        return False

    return matches(prefill_roles, p_cycle) and matches(decode_roles, list(decode_roles))

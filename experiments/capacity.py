"""Hourly capacity model; all inputs are synthetic."""
from math import ceil


def evaluate(traffic, strategy, capacity=300, base=3, owned_rate=4, cloud_rate=6, integration_rate=2):
    if capacity <= 0 or base < 0 or any(x < 0 for x in traffic):
        raise ValueError('Invalid capacity or demand')
    if strategy not in ('fixed', 'hybrid', 'cloud'):
        raise ValueError('Unknown strategy')
    rows = []
    for demand in traffic:
        required = ceil(demand / capacity)
        owned = 0 if strategy == 'cloud' else base
        rented = required if strategy == 'cloud' else max(0, required-base) if strategy == 'hybrid' else 0
        available = (owned+rented)*capacity
        rows.append(dict(demand=demand, owned=owned, rented=rented, capacity=available,
                         gap=max(0,demand-available), cost=owned*owned_rate+rented*cloud_rate+(integration_rate if strategy=='hybrid' else 0)))
    return rows


if __name__ == '__main__':
    traffic = [600, 900, 1800, 3600, 1200, 600]
    for strategy in ('fixed', 'hybrid', 'cloud'):
        rows = evaluate(traffic, strategy)
        total = sum(r['capacity'] for r in rows)
        served = sum(min(r['capacity'],r['demand']) for r in rows)
        print(strategy, 'cost=', sum(r['cost'] for r in rows), 'unserved requests=', sum(r['gap']*3600 for r in rows), 'utilization=', round(served/total*100,2) if total else 0)

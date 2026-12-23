"""Conceptual stock consistency demonstration, not a concurrent database."""
def simulate(stock, local_orders, cloud_orders, integrated):
    if min(stock, local_orders, cloud_orders) < 0:
        raise ValueError('Negative input')
    accepted = min(stock, local_orders+cloud_orders) if integrated else min(stock,local_orders)+min(stock,cloud_orders)
    return {'accepted': accepted, 'oversold': max(0,accepted-stock), 'remaining': max(0,stock-accepted)}

if __name__ == '__main__':
    for integrated in (False, True):
        print('integrated=', integrated, simulate(10,8,6,integrated))

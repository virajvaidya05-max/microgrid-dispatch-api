from validation import number

def calculate(data):
    capacity = number(data['battery_kwh'], 'battery_kwh')
    slots = data['slots']
    if not isinstance(slots, list) or not slots or len(slots) > 1000:
        raise ValueError('slots must contain 1–1000 entries')
    rows = [(number(s['demand_kwh'], 'demand_kwh'), number(s['price_per_kwh'], 'price_per_kwh')) for s in slots]
    allocation = [0.0] * len(rows)
    remaining = capacity
    for i in sorted(range(len(rows)), key=lambda i: (-rows[i][1], i)):
        allocation[i] = min(rows[i][0], remaining)
        remaining -= allocation[i]
    return {'battery_dispatch_kwh': allocation, 'remaining_kwh': remaining,
            'estimated_savings': round(sum(a * r[1] for a, r in zip(allocation, rows)), 4)}

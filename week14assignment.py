def map_orders(order_log):
    ordered = {order['tracking_num']: order['customer_city'] for order in order_log}
    return ordered
def check_shipments(ordered, scanned_tracking_nums):
    order_set = set(ordered)
    scanned_set = set(scanned_tracking_nums)
    delayed_orders = order_set - scanned_set
    phantom_shipments = scanned_set - order_set
    return delayed_orders, phantom_shipments
def format_delay_notices(ordered, delayed_set):
    formatted = [f"DELAYED: Package {tracking} to {ordered[tracking]}" for tracking in delayed_set]
    formatted.sort(key=lambda x: x.split('to')[1])
    return formatted


orders = [
    {'tracking_num': "TN100", 'customer_city': "New York"},
    {'tracking_num': "TN101", 'customer_city': "London"},
    {'tracking_num': "TN102", 'customer_city': "Tokyo"}
]

scanned = ["TN100", "TN102", "TN999"]

ordered = map_orders(orders)
delayed_orders, phantom_shipments = check_shipments(ordered, scanned)
formatted = format_delay_notices(ordered, delayed_orders)

print(f"Delayed Orders:", delayed_orders)
print(f"Phantom Shipment:", phantom_shipments)
print(f"Report:", formatted)
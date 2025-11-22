import json


def get_order_status(order_id: str) -> str:
    """
    Get the status of an order based on the order id.
    """
    if not order_id:
        return json.dumps({"error": "Please provide the order id"})

    # Read the mock order.json file, change this line to below if you want to use database instead of mock data
    with open("mock/order.json", "r") as f:
        orders = json.load(f)

    # Find the order with the given order id
    for order in orders["orders"]:
        if order['order_id'] == order_id:
            return json.dumps(order)

    return json.dumps({"error": "Order not found"})

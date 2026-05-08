MONITORED_STATUSES = ["RESERVED", "CONFIRMED", "PRODUCING", "RELEASED"]
ACTIVE_STATUSES = ["RESERVED", "CONFIRMED", "PRODUCING"]


def get_orders_by_status(orders: dict) -> dict[str, list[dict]]:
    return {status: orders.get(status, []) for status in MONITORED_STATUSES}

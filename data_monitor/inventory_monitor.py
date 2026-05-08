import json
from pathlib import Path

from .order_monitor import ACTIVE_STATUSES


def load_inventory(path: Path | str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def compute_status(inventory: dict, orders: dict) -> list[dict]:
    active_qty_by_sample: dict[str, int] = {}
    for status in ACTIVE_STATUSES:
        for order in orders.get(status, []):
            sid = order["sample_id"]
            active_qty_by_sample[sid] = active_qty_by_sample.get(sid, 0) + order["quantity"]

    rows = []
    for sid, entry in inventory.items():
        stock = entry["stock"]
        active_qty = active_qty_by_sample.get(sid, 0)

        if stock == 0:
            stock_status = "고갈"
        elif stock < active_qty:
            stock_status = "부족"
        else:
            stock_status = "여유"

        rows.append({"sample_id": sid, "stock": stock, "active_qty": active_qty, "status": stock_status})

    return rows

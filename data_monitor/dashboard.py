import unicodedata
from datetime import datetime
from pathlib import Path

from .order_monitor import get_orders_by_status
from .inventory_monitor import load_inventory, compute_status

_INVENTORY_PATH = Path(__file__).parent.parent / "data" / "inventory.json"
_SEPARATOR = "=" * 50

# Column spec: (header, dict_key, display_width, right_align)
_ORDER_COLUMNS = [
    ("주문번호", "order_no",      18, False),
    ("시료번호", "sample_id",      8, False),
    ("고객명",   "customer_name", 10, False),
    ("수량",     "quantity",       4, True),
]

_INVENTORY_COLUMNS = [
    ("시료번호",       "sample_id",  8,  False),
    ("재고 수량",      "stock",      9,  True),
    ("활성 주문 수량", "active_qty", 14, True),
    ("상태",           "status",     4,  False),
]


def _display_width(s: str) -> int:
    return sum(2 if unicodedata.east_asian_width(c) in ("W", "F") else 1 for c in s)


def _ljust(s: str, width: int) -> str:
    return s + " " * max(0, width - _display_width(s))


def _rjust(s: str, width: int) -> str:
    return " " * max(0, width - _display_width(s)) + s


def _print_table(columns: list[tuple], rows: list[dict]) -> None:
    def _fmt(s: str, width: int, right: bool) -> str:
        return _rjust(s, width) if right else _ljust(s, width)

    divs   = ["─" + "─" * w + "─" for _, _, w, _ in columns]
    top    = "  ┌" + "┬".join(divs) + "┐"
    mid    = "  ├" + "┼".join(divs) + "┤"
    bot    = "  └" + "┴".join(divs) + "┘"
    header = "  │ " + " │ ".join(_ljust(h, w) for h, _, w, _ in columns) + " │"

    print(top)
    print(header)
    print(mid)
    for row in rows:
        cells = [_fmt(str(row[k]), w, r) for _, k, w, r in columns]
        print("  │ " + " │ ".join(cells) + " │")
    print(bot)


def show(orders: dict) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(_SEPARATOR)
    print(f" DataMonitor — {now}")
    print(_SEPARATOR)

    print("\n[주문 현황]\n")
    for status, order_list in get_orders_by_status(orders).items():
        print(f"  {status} ({len(order_list)}건)")
        if order_list:
            _print_table(_ORDER_COLUMNS, order_list)
        else:
            print("  (없음)")
        print()

    print("[재고 현황]\n")
    inventory = load_inventory(_INVENTORY_PATH)
    rows = compute_status(inventory, orders)
    _print_table(_INVENTORY_COLUMNS, rows)

    print()
    print(_SEPARATOR)

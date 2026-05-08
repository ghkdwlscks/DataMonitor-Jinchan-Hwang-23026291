import sys

from data_monitor import dashboard

ORDERS = {
    "RESERVED": [
        {"order_no": "ORD-20260508-0000", "sample_id": "S-001", "customer_name": "홍길동", "quantity": 3},
        {"order_no": "ORD-20260508-0001", "sample_id": "S-002", "customer_name": "김철수", "quantity": 1},
    ],
    "CONFIRMED": [],
    "PRODUCING": [
        {"order_no": "ORD-20260507-0003", "sample_id": "S-001", "customer_name": "이영희", "quantity": 2},
    ],
    "RELEASED": [
        {"order_no": "ORD-20260506-0001", "sample_id": "S-003", "customer_name": "박민준", "quantity": 5},
    ],
}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    dashboard.show(ORDERS)

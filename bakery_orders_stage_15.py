# === Stage 15: Слияние записей ===
# Project: BakeryOrders
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Any


@dataclass
class Order:
    client: str
    date: date
    amount: float
    status: str
    items: list[Any] = field(default_factory=list)


@dataclass
class Position:
    product: str
    quantity: int
    price: float


def select_by_rule(values: list[Any], rule: str) -> Any:
    if rule == "first":
        return values[0]
    if rule == "last":
        return values[-1]
    if rule == "max":
        return max(values)
    if rule == "min":
        return min(values)
    if rule == "max_amount":
        return max(values, key=lambda o: o.amount)
    if rule == "min_amount":
        return min(values, key=lambda o: o.amount)
    if rule == "max_date":
        return max(values, key=lambda o: o.date)
    if rule == "min_date":
        return min(values, key=lambda o: o.date)
    if rule == "max_status":
        return max(values, key=lambda o: o.status)
    if rule == "min_status":
        return min(values, key=lambda o: o.status)
    raise ValueError(f"unknown rule: {rule}")


def merge_orders(orders: list[Order], field_rules: dict[str, str]) -> Order:
    if not orders:
        raise ValueError("orders list is empty")

    merged = Order(
        client=select_by_rule([o.client for o in orders], field_rules["client"]),
        date=select_by_rule([o.date for o in orders], field_rules["date"]),
        amount=select_by_rule([o.amount for o in orders], field_rules["amount"]),
        status=select_by_rule([o.status for o in orders], field_rules["status"]),
        items=[],
    )

    merged_items: list[Position] = []
    for order in orders:
        for item in order.items:
            if isinstance(item, Position):
                existing = next(
                    (p for p in merged_items if p.product == item.product), None
                )
                if existing:
                    existing.quantity += item.quantity
                    existing.price = max(existing.price, item.price)
                else:
                    merged_items.append(Position(item.product, item.quantity, item.price))
            else:
                merged_items.append(item)
    merged.items = merged_items

    return merged


if __name__ == "__main__":
    first = Order("Client A", date(2024, 1, 1), 100.0, "open", [Position("Bread", 2, 50.0)])
    second = Order("Client B", date(2024, 1, 2), 150.0, "closed", [Position("Bread", 1, 40.0), Position("Cake", 3, 30.0)])
    third = Order("Client C", date(2024, 1, 3), 200.0, "open", [Position("Cake", 1, 25.0)])

    field_rules = {
        "client": "first",
        "date": "max_date",
        "amount": "max_amount",
        "status": "max_status",
    }

    result = merge_orders([first, second, third], field_rules)
    print("Merged order:")
    print(f"  client: {result.client}")
    print(f"  date: {result.date}")
    print(f"  amount: {result.amount}")
    print(f"  status: {result.status}")
    print("  items:")
    for item in result.items:
        print(f"    {item.product}: {item.quantity} x {item.price}")

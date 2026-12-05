# === Stage 16: Массовое обновление ===
# Project: BakeryOrders
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Callable, Iterable, Iterator


@dataclass
class Order:
    client: str
    order_date: date
    amount: float
    status: str


def preview_changes(
    orders: Iterable[Order],
    predicate: Callable[[Order], bool],
    updates: Callable[[Order], None],
) -> list[tuple[Order, dict]]:
    selected = [order for order in orders if predicate(order)]
    if not selected:
        return []
    changes: list[tuple[Order, dict]] = []
    for order in selected:
        before = {
            "client": order.client,
            "order_date": order.order_date,
            "amount": order.amount,
            "status": order.status,
        }
        updates(order)
        changes.append((order, before))
    return changes


def apply_updates(
    orders: list[Order],
    predicate: Callable[[Order], bool],
    updates: Callable[[Order], None],
) -> list[tuple[Order, dict]]:
    return preview_changes(orders, predicate, updates)


def bulk_update_orders(
    orders: list[Order],
    predicate: Callable[[Order], bool],
    updates: Callable[[Order], None],
) -> list[tuple[Order, dict]]:
    return apply_updates(orders, predicate, updates)


def filter_by_status(orders: list[Order], status: str) -> list[Order]:
    return [order for order in orders if order.status == status]


def set_status(orders: list[Order], status: str) -> None:
    for order in orders:
        order.status = status


def print_preview(changes: list[tuple[Order, dict]]) -> None:
    if not changes:
        print("Нет выбранных заказов для изменения.")
        return
    print(f"Выбрано заказов: {len(changes)}")
    for order, before in changes:
        print(
            f"  Заказ клиента '{order.client}' от {order.order_date}: "
            f"сумма {order.amount}, статус '{before['status']}' -> "
            f"'{order.status}'"
        )


def commit_changes(changes: list[tuple[Order, dict]]) -> None:
    for _, _ in changes:
        pass
    print(f"Применено {len(changes)} изменений.")


@dataclass
class OrderRepository:
    orders: list[Order] = field(default_factory=list)

    def add_order(self, order: Order) -> None:
        self.orders.append(order)

    def preview(self, predicate: Callable[[Order], bool], updates: Callable[[Order], None]) -> list[tuple[Order, dict]]:
        return preview_changes(self.orders, predicate, updates)

    def apply(self, predicate: Callable[[Order], bool], updates: Callable[[Order], None]) -> list[tuple[Order, dict]]:
        return apply_updates(self.orders, predicate, updates)

# === Stage 19: Смена статуса ===
# Project: BakeryOrders
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class OrderStatus(str, Enum):
    NEW = "new"
    ACCEPTED = "accepted"
    PREPARING = "preparing"
    READY = "ready"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


@dataclass
class Order:
    client: str
    date: datetime
    amount: float
    status: OrderStatus = OrderStatus.NEW
    reason: Optional[str] = None

    def set_status(self, new_status: OrderStatus, reason: str) -> None:
        if new_status == self.status:
            raise ValueError(f"Статус '{new_status.value}' уже активен")
        allowed = self._allowed_transitions()
        if new_status not in allowed.get(self.status, []):
            raise ValueError(
                f"Недопустимый переход из '{self.status.value}' "
                f"в '{new_status.value}'"
            )
        if not reason:
            raise ValueError("Причина перехода обязательна")
        self.status = new_status
        self.reason = reason


@dataclass
class Position:
    name: str
    quantity: int
    price: float


class BakeryOrders:
    def __init__(self) -> None:
        self._orders: dict[str, Order] = {}

    def add_order(self, client: str, date: datetime, amount: float) -> Order:
        order = Order(client=client, date=date, amount=amount)
        self._orders[client] = order
        return order

    def get_order(self, client: str) -> Optional[Order]:
        return self._orders.get(client)

    def _allowed_transitions(self) -> dict[OrderStatus, list[OrderStatus]]:
        return {
            OrderStatus.NEW: [OrderStatus.ACCEPTED, OrderStatus.CANCELLED],
            OrderStatus.ACCEPTED: [OrderStatus.PREPARING, OrderStatus.CANCELLED],
            OrderStatus.PREPARING: [OrderStatus.READY],
            OrderStatus.READY: [OrderStatus.DELIVERED, OrderStatus.CANCELLED],
            OrderStatus.DELIVERED: [],
            OrderStatus.CANCELLED: [],
        }


if __name__ == "__main__":
    bakery = BakeryOrders()
    order = bakery.add_order("Иванов", datetime(2024, 5, 1), 1250.0)
    print("Создан заказ:", order.status.value)
    try:
        order.set_status(OrderStatus.READY, "Срочный заказ")
    except ValueError as error:
        print("Ошибка:", error)
    try:
        order.set_status(OrderStatus.DELIVERED, "Готово к выдаче")
    except ValueError as error:
        print("Ошибка:", error)
    order.set_status(OrderStatus.PREPARING, "Приём заказа")
    print("Текущий статус:", order.status.value, "| Причина:", order.reason)

# === Stage 18: План выпечки ===
# Project: BakeryOrders
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Batch:
    """Группа заказов, выпеченных в один день и доставленных одному клиенту."""

    day: date
    client: str
    orders: list = field(default_factory=list)

    def add(self, order):
        self.orders.append(order)

    def total(self):
        return sum(order.amount for order in self.orders)


def group_by_day_and_client(orders):
    batches = {}
    for order in orders:
        key = (order.date, order.client)
        batch = batches.get(key)
        if batch is None:
            batch = Batch(day=order.date, client=order.client)
            batches[key] = batch
        batch.add(order)
    return list(batches.values())


@dataclass
class Order:
    client: str
    date: date
    amount: float
    status: str = "new"


if __name__ == "__main__":
    sample = [
        Order("Педагогический колледж", date(2024, 5, 10), 1500.0, "new"),
        Order("СДЮШОР", date(2024, 5, 10), 800.0, "new"),
        Order("Офис", date(2024, 5, 10), 300.0, "new"),
        Order("Кафе", date(2024, 5, 11), 2200.0, "new"),
    ]

    batches = group_by_day_and_client(sample)
    for batch in sorted(batches, key=lambda b: (b.day, b.client)):
        print(f"{batch.day} | {batch.client} | {batch.total()}")

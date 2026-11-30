# === Stage 14: Поиск дубликатов ===
# Project: BakeryOrders
from datetime import date


def normalize_client(client):
    if not client:
        return ""
    return client.strip().lower()


def normalize_amount(amount):
    if amount is None:
        return 0
    try:
        return round(float(amount), 2)
    except (TypeError, ValueError):
        return 0


def normalize_date(day):
    if not day:
        return None
    try:
        return date.fromisoformat(str(day).strip())
    except (TypeError, ValueError):
        return None


def normalize_status(status):
    if not status:
        return ""
    return str(status).strip().lower()


def normalize_position(position):
    if not position:
        return ""
    return str(position).strip().lower()


def normalize_order(order):
    return (
        normalize_client(order.get("client")),
        normalize_date(order.get("day")),
        normalize_amount(order.get("amount")),
        normalize_position(order.get("position")),
        normalize_status(order.get("status")),
    )


def find_duplicate_orders(orders):
    if not orders:
        return []
    normalized = [normalize_order(order) for order in orders]
    seen = {}
    duplicates = []
    for index, key in enumerate(normalized):
        if key in seen and seen[key] != index:
            duplicates.append((seen[key], index, key))
        else:
            seen[key] = index
    return duplicates


def report_duplicates(orders):
    duplicates = find_duplicate_orders(orders)
    if not duplicates:
        return "Дубликаты не найдены"
    message = "Найдено {count} дубликатов:\n".format(count=len(duplicates))
    for first, second, key in duplicates:
        message += "  Заказ #{first} и заказ #{second} совпадают по: {fields}\n".format(
            first=first + 1,
            second=second + 1,
            fields=", ".join(field for field, value in key if value),
        )
    return message


if __name__ == "__main__":
    sample = [
        {"client": "Иван Иванов", "day": "2024-05-01", "amount": 1000, "position": "хлеб", "status": "готов"},
        {"client": "иван иванов", "day": "2024-05-01", "amount": "1000", "position": "Хлеб", "status": "Готов"},
        {"client": "Мария", "day": "2024-05-02", "amount": 500, "position": "булка", "status": "готов"},
    ]
    print(report_duplicates(sample))

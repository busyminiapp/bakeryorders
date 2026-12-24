# === Stage 23: Аномальные значения ===
# Project: BakeryOrders
from statistics import mean, median, pstdev


def find_anomalies(records, field, k=2.0):
    """
    Выявляет аномальные значения числового поля простым статистическим
    методом: отклонение больше k*std от среднего.

    records - список словарей, содержащих поле field с числовыми значениями.
    field   - имя числового поля (например, "сумма").
    k       - коэффициент отклонения в единицах стандартного отклонения.

    Возвращает список кортежей (индекс, значение), отсортированный по
    возрастанию абсолютного отклонения.
    """
    values = [record.get(field) for record in records]
    values = [v for v in values if isinstance(v, (int, float))]

    if len(values) < 2:
        return []

    avg = mean(values)
    std = pstdev(values)

    if std == 0:
        return []

    deviations = []
    for index, record in enumerate(records):
        value = record.get(field)
        if isinstance(value, (int, float)):
            deviation = abs(value - avg)
            if deviation > k * std:
                deviations.append((index, value, deviation))

    deviations.sort(key=lambda item: item[2])
    return [(index, value) for index, value, _ in deviations]


if __name__ == "__main__":
    sample = [
        {"клиент": "Иван", "дата": "2024-01-01", "сумма": 1500},
        {"клиент": "Мария", "дата": "2024-01-02", "сумма": 2100},
        {"клиент": "Петр", "дата": "2024-01-03", "сумма": 1800},
        {"клиент": "Ольга", "дата": "2024-01-04", "сумма": 1950},
        {"клиент": "Сергей", "дата": "2024-01-05", "сумма": 1700},
        {"клиент": "Анна", "дата": "2024-01-06", "сумма": 9500},
    ]

    anomalies = find_anomalies(sample, "сумма")
    for index, value in anomalies:
        print(f"Аномальный заказ #{index}: сумма={value}")

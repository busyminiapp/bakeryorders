# === Stage 22: Скользящее среднее ===
# Project: BakeryOrders
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("window должен быть положительным числом")
    values = list(values)
    if len(values) < window:
        raise ValueError("нужно не меньше значений, чем длина скользящего окна")
    total = sum(values[:window])
    result = [total / window]
    for i in range(1, len(values) - window + 1):
        total += values[i + window - 1] - values[i - 1]
        result.append(total / window)
    return result


def moving_average_by_key(records, key_field, value_field, window):
    ordered = sorted(records, key=lambda record: record.get(key_field))
    series = deque([record.get(value_field) for record in ordered], maxlen=window)
    result = []
    for record in ordered:
        if record.get(value_field) is not None:
            series.append(record.get(value_field))
        if len(series) == window:
            result.append(sum(series) / window)
    return result

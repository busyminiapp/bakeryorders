# === Stage 20: История изменений ===
# Project: BakeryOrders
from datetime import datetime


class ChangeRecord:
    def __init__(self, changed_at, field, old_value, new_value):
        self.changed_at = changed_at
        self.field = field
        self.old_value = old_value
        self.new_value = new_value

    def snapshot(self):
        return {
            "changed_at": self.changed_at,
            "field": self.field,
            "old_value": self.old_value,
            "new_value": self.new_value,
        }


class OrderHistory:
    def __init__(self):
        self.records = []

    def record_change(self, field, old_value, new_value):
        self.records.append(
            ChangeRecord(
                changed_at=datetime.now().isoformat(sep=" "),
                field=field,
                old_value=old_value,
                new_value=new_value,
            )
        )

    def latest(self):
        return self.records[-1] if self.records else None

    def since(self, date):
        return [
            r for r in self.records if r.changed_at >= date
        ]

    def summary(self):
        return list(self.records)

# === Stage 21: Месячный отчёт ===
# Project: BakeryOrders
from collections import defaultdict
from datetime import date


class MonthReport:
    def __init__(self, orders, previous_orders=None):
        self.orders = orders
        self.previous_orders = previous_orders or []

    def _group_by_month(self, orders):
        grouped = defaultdict(list)
        for order in orders:
            month_key = (order.date.year, order.date.month)
            grouped[month_key].append(order)
        return grouped

    def monthly_totals(self):
        totals = defaultdict(lambda: {"count": 0, "sum": 0.0})
        for order in self.orders:
            month_key = (order.date.year, order.date.month)
            totals[month_key]["count"] += 1
            totals[month_key]["sum"] += order.amount
        return {month: {"count": v["count"], "sum": v["sum"]} for month, v in totals.items()}

    def previous_month_totals(self):
        totals = self.monthly_totals(self.previous_orders)
        return {month: {"count": v["count"], "sum": v["sum"]} for month, v in totals.items()}

    def compare_month(self, current_month):
        current_month_key = (current_month.year, current_month.month)
        current = self.monthly_totals().get(current_month_key, {"count": 0, "sum": 0.0})
        previous_month_key = self._previous_month_key(current_month)
        previous = self.previous_month_totals().get(previous_month_key, {"count": 0, "sum": 0.0})
        return {
            "current": current,
            "previous": previous,
            "count_diff": current["count"] - previous["count"],
            "sum_diff": current["sum"] - previous["sum"],
            "sum_growth_percent": (
                (current["sum"] - previous["sum"]) / previous["sum"] * 100
                if previous["sum"] else 0.0
            ),
        }

    def _previous_month_key(self, current_month):
        if current_month.month == 1:
            return (current_month.year - 1, 12)
        return (current_month.year, current_month.month - 1)

    def summary(self, report_month):
        month_key = (report_month.year, report_month.month)
        current = self.monthly_totals().get(month_key, {"count": 0, "sum": 0.0})
        previous = self.previous_month_totals().get(self._previous_month_key(report_month), {"count": 0, "sum": 0.0})
        comparison = self.compare_month(report_month)
        return {
            "report_month": report_month,
            "orders_count": current["count"],
            "total_sum": current["sum"],
            "previous_orders_count": previous["count"],
            "previous_total_sum": previous["sum"],
            "orders_count_diff": comparison["count_diff"],
            "total_sum_diff": comparison["sum_diff"],
            "total_sum_growth_percent": comparison["sum_growth_percent"],
        }

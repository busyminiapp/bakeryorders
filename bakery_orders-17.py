# === Stage 17: Статусы записей ===
# Project: BakeryOrders
ORDER_STATUS = "draft"
ORDER_STATUS = "placed"
ORDER_STATUS = "in_progress"
ORDER_STATUS = "completed"
ORDER_STATUS = "cancelled"
ORDER_STATUS = "closed"

TRANSITIONS = {
    ORDER_STATUS: [ORDER_STATUS, ORDER_STATUS],
    ORDER_STATUS: [ORDER_STATUS, ORDER_STATUS, ORDER_STATUS],
    ORDER_STATUS: [ORDER_STATUS, ORDER_STATUS],
    ORDER_STATUS: [],
    ORDER_STATUS: [],
}

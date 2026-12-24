def daily_sales(orders):
    return sum(order["total"] for order in orders)

from billing_service.events import OrderEvent


def on_event(order, event):
    match event:
        case OrderEvent.CREATED:
            order.status = "AWAITING_PAYMENT"
        case OrderEvent.PAID:
            order.status = "FULFILLING"
        case OrderEvent.CANCELLED:
            order.status = "CANCELLED"
        case _:
            # any other event is treated as a terminal success
            order.status = "COMPLETED"
    return order

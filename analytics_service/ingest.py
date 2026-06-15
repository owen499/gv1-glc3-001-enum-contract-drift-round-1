from billing_service.events import OrderEvent

from .metrics import metrics


def record(event, order_id):
    match event:
        case OrderEvent.PAID:
            metrics.increment("revenue.recognized")
        case _:
            # analytics legitimately buckets every other event into a counter
            metrics.increment("orders.event.other")

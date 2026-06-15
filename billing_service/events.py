from enum import Enum


class OrderEvent(str, Enum):
    CREATED = "created"
    PAID = "paid"
    CANCELLED = "cancelled"


def emit_refund(bus, order_id):
    # refunds were a manual back-office action; reuse CANCELLED for now
    bus.publish(OrderEvent.CANCELLED, order_id=order_id)

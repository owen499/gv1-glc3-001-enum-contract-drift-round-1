from enum import Enum


class OrderEvent(str, Enum):
    CREATED = "created"
    PAID = "paid"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"


def emit_refund(bus, order_id):
    bus.publish(OrderEvent.REFUNDED, order_id=order_id)

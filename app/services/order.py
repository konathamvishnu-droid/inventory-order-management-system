from app.models.order import (
    Order,
    OrderStatus,
)
def get_orders(
    db: Session
):
    return get_all_orders(db)
def update_order_status(
    db: Session,
    order_id: int,
    new_status: OrderStatus
):
    order = get_order_by_id(
        db,
        order_id
    )

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    transitions = {
        OrderStatus.PENDING: [
            OrderStatus.CONFIRMED,
            OrderStatus.CANCELLED
        ],

        OrderStatus.CONFIRMED: [
            OrderStatus.SHIPPED,
            OrderStatus.CANCELLED
        ],

        OrderStatus.SHIPPED: [
            OrderStatus.DELIVERED
        ],

        OrderStatus.DELIVERED: [],

        OrderStatus.CANCELLED: []
    }

    if (
        new_status
        not in transitions[order.status]
    ):

        raise HTTPException(
            status_code=400,
            detail="Invalid status transition"
        )

    order.status = new_status

    db.commit()

    db.refresh(order)

    return order
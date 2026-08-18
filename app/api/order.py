from app.models.order import OrderStatus
from app.services.order import (
    create_customer_order,
    get_orders,
    update_order_status,
)
@router.get(
    "",
    response_model=list[OrderResponse]
)
def read_orders(
    db: Session = Depends(get_db)
):
    return get_orders(db)
@router.put(
    "/{order_id}/confirm",
    response_model=OrderResponse
)
def confirm_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    return update_order_status(
        db,
        order_id,
        OrderStatus.CONFIRMED
    )


@router.put(
    "/{order_id}/ship",
    response_model=OrderResponse
)
def ship_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    return update_order_status(
        db,
        order_id,
        OrderStatus.SHIPPED
    )


@router.put(
    "/{order_id}/deliver",
    response_model=OrderResponse
)
def deliver_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    return update_order_status(
        db,
        order_id,
        OrderStatus.DELIVERED
    )


@router.put(
    "/{order_id}/cancel",
    response_model=OrderResponse
)
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    return update_order_status(
        db,
        order_id,
        OrderStatus.CANCELLED
    )
from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.payment import (
    Payment,
    PaymentStatus,
)
from app.repositories.payment import (
    create_payment,
    get_payment_by_id,
    get_payment_by_order,
)
from app.schemas.payment import PaymentCreate


def make_payment(
    db: Session,
    data: PaymentCreate
):
    order = (
        db.query(Order)
        .filter(
            Order.id == data.order_id
        )
        .first()
    )

    if not order:

        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    existing_payment = get_payment_by_order(
        db,
        data.order_id
    )

    if existing_payment:

        raise HTTPException(
            status_code=400,
            detail="Payment already exists"
        )

    payment = Payment(
        order_id=data.order_id,
        amount=order.total_amount,
        payment_method=data.payment_method,
        payment_date=datetime.utcnow(),
        status=PaymentStatus.PAID
    )

    return create_payment(
        db,
        payment
    )


def get_payment(
    db: Session,
    payment_id: int
):
    payment = get_payment_by_id(
        db,
        payment_id
    )

    if not payment:

        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    return payment


def refund_payment(
    db: Session,
    payment_id: int
):
    payment = get_payment_by_id(
        db,
        payment_id
    )

    if not payment:

        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    if payment.status == PaymentStatus.REFUNDED:

        raise HTTPException(
            status_code=400,
            detail="Payment already refunded"
        )

    payment.status = PaymentStatus.REFUNDED

    db.commit()

    db.refresh(payment)

    return payment
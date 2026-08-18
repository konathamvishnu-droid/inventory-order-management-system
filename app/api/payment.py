from fastapi import (
    APIRouter,
    Depends,
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.payment import (
    PaymentCreate,
    PaymentResponse,
)
from app.services.payment import (
    get_payment,
    make_payment,
    refund_payment,
)

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.post(
    "",
    response_model=PaymentResponse
)
def create(
    payment: PaymentCreate,
    db: Session = Depends(get_db)
):
    return make_payment(
        db,
        payment
    )


@router.get(
    "/{payment_id}",
    response_model=PaymentResponse
)
def read(
    payment_id: int,
    db: Session = Depends(get_db)
):
    return get_payment(
        db,
        payment_id
    )


@router.post(
    "/{payment_id}/refund",
    response_model=PaymentResponse
)
def refund(
    payment_id: int,
    db: Session = Depends(get_db)
):
    return refund_payment(
        db,
        payment_id
    )
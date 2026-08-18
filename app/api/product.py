from app.core.permissions import (
    staff_required
)

from app.models.user import User
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.product import (
    ProductCreate,
    ProductResponse,
)
from app.services.product import (
    add_product,
    list_products,
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post(
    "",
    response_model=ProductResponse
)
def create(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    return add_product(
        db,
        product
    )


@router.get(
    "",
    response_model=list[ProductResponse]
)
def read(
    db: Session = Depends(get_db)
):
    return list_products(db)
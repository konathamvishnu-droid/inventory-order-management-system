from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.category import (
    CategoryCreate,
    CategoryResponse,
)
from app.services.category import (
    add_category,
    list_categories,
)

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post(
    "",
    response_model=CategoryResponse
)
def create(
    category: CategoryCreate,
    db: Session = Depends(get_db)
):

    return add_category(
        db,
        category
    )


@router.get(
    "",
    response_model=list[CategoryResponse]
)
def read(
    db: Session = Depends(get_db)
):

    return list_categories(db)
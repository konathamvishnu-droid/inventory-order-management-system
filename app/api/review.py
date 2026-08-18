from fastapi import (
    APIRouter,
    Depends
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.review import (
    ReviewCreate,
    ReviewResponse,
    ReviewUpdate
)
from app.services.review import (
    add_review,
    get_product_reviews,
    remove_review,
    update_review
)

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)


@router.post(
    "",
    response_model=ReviewResponse
)
def create(
    review: ReviewCreate,
    db: Session = Depends(get_db)
):

    return add_review(
        db,
        review
    )


@router.get(
    "/product/{product_id}",
    response_model=list[ReviewResponse]
)
def read(
    product_id: int,
    db: Session = Depends(get_db)
):

    return get_product_reviews(
        db,
        product_id
    )


@router.put(
    "/{review_id}",
    response_model=ReviewResponse
)
def update(
    review_id: int,
    data: ReviewUpdate,
    db: Session = Depends(get_db)
):

    return update_review(
        db,
        review_id,
        data
    )


@router.delete(
    "/{review_id}"
)
def delete(
    review_id: int,
    db: Session = Depends(get_db)
):

    return remove_review(
        db,
        review_id
    )
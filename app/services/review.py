from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.order import (
    Order,
    OrderStatus
)
from app.models.order_item import OrderItem
from app.models.review import Review
from app.repositories.review import (
    create_review,
    delete_review,
    get_review_by_id,
    get_reviews_by_product
)
from app.schemas.review import (
    ReviewCreate,
    ReviewUpdate
)


def add_review(
    db: Session,
    data: ReviewCreate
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

    purchased_product = (
        db.query(OrderItem)
        .filter(
            OrderItem.order_id == data.order_id,
            OrderItem.product_id == data.product_id
        )
        .first()
    )

    if not purchased_product:

        raise HTTPException(
            status_code=400,
            detail="Product was not purchased"
        )

    if order.customer_id != data.customer_id:

        raise HTTPException(
            status_code=400,
            detail="Invalid customer"
        )

    if order.status != OrderStatus.DELIVERED:

        raise HTTPException(
            status_code=400,
            detail="Only delivered orders can be reviewed"
        )

    existing_review = (
        db.query(Review)
        .filter(
            Review.product_id == data.product_id,
            Review.customer_id == data.customer_id,
            Review.order_id == data.order_id
        )
        .first()
    )

    if existing_review:

        raise HTTPException(
            status_code=400,
            detail="Review already exists"
        )

    review = Review(
        product_id=data.product_id,
        customer_id=data.customer_id,
        order_id=data.order_id,
        rating=data.rating,
        review=data.review
    )

    return create_review(
        db,
        review
    )
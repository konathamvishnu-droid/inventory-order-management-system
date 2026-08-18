from sqlalchemy.orm import Session

from app.models.review import Review


def create_review(
    db: Session,
    review: Review
):
    db.add(review)

    db.commit()

    db.refresh(review)

    return review


def get_review_by_id(
    db: Session,
    review_id: int
):
    return (
        db.query(Review)
        .filter(
            Review.id == review_id
        )
        .first()
    )


def get_reviews_by_product(
    db: Session,
    product_id: int
):
    return (
        db.query(Review)
        .filter(
            Review.product_id == product_id
        )
        .all()
    )


def delete_review(
    db: Session,
    review: Review
):
    db.delete(review)

    db.commit()
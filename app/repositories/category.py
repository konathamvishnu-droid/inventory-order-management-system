from sqlalchemy.orm import Session

from app.models.category import Category


def get_category_by_name(
    db: Session,
    name: str
):
    return (
        db.query(Category)
        .filter(Category.name == name)
        .first()
    )


def create_category(
    db: Session,
    category: Category
):
    db.add(category)

    db.commit()

    db.refresh(category)

    return category


def get_all_categories(
    db: Session
):
    return db.query(Category).all()
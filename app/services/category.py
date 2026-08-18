from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.category import Category
from app.repositories.category import (
    create_category,
    get_all_categories,
    get_category_by_name,
)
from app.schemas.category import CategoryCreate


def add_category(
    db: Session,
    data: CategoryCreate
):
    existing = get_category_by_name(
        db,
        data.name
    )

    if existing:

        raise HTTPException(
            status_code=400,
            detail="Category already exists"
        )

    category = Category(
        name=data.name,
        description=data.description
    )

    return create_category(
        db,
        category
    )


def list_categories(
    db: Session
):
    return get_all_categories(
        db
    )
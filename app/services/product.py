from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.category import Category
from app.models.product import Product
from app.repositories.product import (
    create_product,
    get_all_products,
    get_product_by_sku,
)
from app.schemas.product import ProductCreate


def add_product(
    db: Session,
    data: ProductCreate
):
    category = (
        db.query(Category)
        .filter(
            Category.id == data.category_id
        )
        .first()
    )

    if not category:

        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    existing_product = get_product_by_sku(
        db,
        data.sku
    )

    if existing_product:

        raise HTTPException(
            status_code=400,
            detail="SKU already exists"
        )

    product = Product(
        name=data.name,
        description=data.description,
        category_id=data.category_id,
        price=data.price,
        sku=data.sku,
        stock_quantity=data.stock_quantity,
        status=data.status,
        image_url=data.image_url
    )

    return create_product(
        db,
        product
    )


def list_products(
    db: Session
):
    return get_all_products(db)
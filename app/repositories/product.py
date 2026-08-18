from sqlalchemy.orm import Session

from app.models.product import Product


def get_product_by_sku(
    db: Session,
    sku: str
):
    return (
        db.query(Product)
        .filter(Product.sku == sku)
        .first()
    )


def create_product(
    db: Session,
    product: Product
):
    db.add(product)

    db.commit()

    db.refresh(product)

    return product


def get_all_products(
    db: Session
):
    return db.query(Product).all()
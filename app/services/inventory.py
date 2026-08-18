from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.inventory import Inventory
from app.models.product import Product
from app.repositories.inventory import (
    create_inventory,
    get_all_inventory,
    get_inventory_by_product,
)
from app.schemas.inventory import (
    InventoryCreate,
    StockUpdate,
)


def add_inventory(
    db: Session,
    data: InventoryCreate
):
    product = (
        db.query(Product)
        .filter(
            Product.id == data.product_id
        )
        .first()
    )

    if not product:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    existing = get_inventory_by_product(
        db,
        data.product_id
    )

    if existing:

        raise HTTPException(
            status_code=400,
            detail="Inventory already exists"
        )

    inventory = Inventory(
        product_id=data.product_id,
        current_stock=data.current_stock,
        minimum_stock_level=data.minimum_stock_level,
        maximum_stock_level=data.maximum_stock_level
    )

    return create_inventory(
        db,
        inventory
    )


def list_inventory(
    db: Session
):
    return get_all_inventory(db)


def add_stock(
    db: Session,
    product_id: int,
    quantity: int
):
    inventory = get_inventory_by_product(
        db,
        product_id
    )

    if not inventory:

        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    inventory.current_stock += quantity

    db.commit()

    db.refresh(inventory)

    return inventory


def remove_stock(
    db: Session,
    product_id: int,
    quantity: int
):
    inventory = get_inventory_by_product(
        db,
        product_id
    )

    if not inventory:

        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    if (
        inventory.current_stock - quantity
        < 0
    ):

        raise HTTPException(
            status_code=400,
            detail="Stock cannot be negative"
        )

    inventory.current_stock -= quantity

    db.commit()

    db.refresh(inventory)

    return inventory
from sqlalchemy.orm import Session

from app.models.inventory import Inventory


def get_inventory_by_product(
    db: Session,
    product_id: int
):
    return (
        db.query(Inventory)
        .filter(
            Inventory.product_id == product_id
        )
        .first()
    )


def create_inventory(
    db: Session,
    inventory: Inventory
):
    db.add(inventory)

    db.commit()

    db.refresh(inventory)

    return inventory


def get_all_inventory(
    db: Session
):
    return db.query(Inventory).all()
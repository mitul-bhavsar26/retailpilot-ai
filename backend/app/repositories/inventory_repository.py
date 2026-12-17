
import uuid
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.inventory import Inventory


def create_inventory(
    db: Session,
    store_id: uuid.UUID,
    product_id: uuid.UUID
) -> Inventory:

    new_inventory = Inventory(
        store_id=store_id,
        product_id=product_id,
        quantity=Decimal("0.000")
    )

    db.add(new_inventory)
    db.flush()

    return new_inventory


def get_inventory_by_id(
    db: Session,
    inventory_id: uuid.UUID
) -> Inventory | None:

    return db.get(Inventory, inventory_id)


def get_inventory_by_store_and_product(
    db: Session,
    store_id: uuid.UUID,
    product_id: uuid.UUID
) -> Inventory | None:

    statement = select(Inventory).where(
        Inventory.store_id == store_id,
        Inventory.product_id == product_id
    )

    return db.scalars(statement).first()


def update_inventory_quantity(
    db: Session,
    inventory: Inventory,
    new_quantity: Decimal
) -> Inventory:

    inventory.quantity = new_quantity

    db.flush()

    return inventory

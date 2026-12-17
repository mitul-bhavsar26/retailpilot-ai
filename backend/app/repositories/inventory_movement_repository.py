
import uuid
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.inventory_movement import InventoryMovement


def create_inventory_movement(
    db: Session,
    store_id: uuid.UUID,
    product_id: uuid.UUID,
    movement_type: str,
    quantity_change: Decimal,
    created_by: uuid.UUID
) -> InventoryMovement:

    new_movement = InventoryMovement(
        store_id=store_id,
        product_id=product_id,
        movement_type=movement_type,
        quantity_change=quantity_change,
        created_by=created_by
    )

    db.add(new_movement)
    db.flush()

    return new_movement


def get_inventory_movements(
    db: Session,
    store_id: uuid.UUID,
    product_id: uuid.UUID
) -> list[InventoryMovement]:

    statement = (
        select(InventoryMovement)
        .where(
            InventoryMovement.store_id == store_id,
            InventoryMovement.product_id == product_id
        )
        .order_by(InventoryMovement.id)
    )

    result = db.scalars(statement).all()

    return result


def get_inventory_movements_by_store(
    db: Session,
    store_id: uuid.UUID
) -> list[InventoryMovement]:

    statement = (
        select(InventoryMovement)
        .where(InventoryMovement.store_id == store_id)
        .order_by(InventoryMovement.id)
    )

    result = db.scalars(statement).all()

    return result

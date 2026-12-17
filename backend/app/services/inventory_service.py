from decimal import Decimal
from uuid import UUID

from sqlalchemy.orm import Session

from app.models.inventory import Inventory
from app.models.inventory_movement import InventoryMovement

from app.repositories.inventory_repository import (
    create_inventory,
    get_inventory_by_store_and_product,
    update_inventory_quantity
)

from app.repositories.inventory_movement_repository import (
    create_inventory_movement,
    get_inventory_movements
)


ALLOWED_MOVEMENT_TYPES = {
    "STOCK_IN",
    "STOCK_OUT",
    "ADJUSTMENT"
}


def get_inventory_service(
    db: Session,
    store_id: UUID,
    product_id: UUID
) -> Inventory | None:

    inventory = get_inventory_by_store_and_product(
        db,
        store_id,
        product_id
    )

    return inventory


def record_inventory_movement(
    db: Session,
    store_id: UUID,
    product_id: UUID,
    movement_type: str,
    quantity_change: Decimal,
    created_by: UUID,
    adjustment_reason: str | None
) -> tuple[Inventory, InventoryMovement]:

    try:
        if movement_type not in ALLOWED_MOVEMENT_TYPES:
            raise ValueError("Invalid inventory movement type")

        if movement_type == "ADJUSTMENT" and (
                adjustment_reason is None or not adjustment_reason.strip()
        ):
            raise ValueError("Adjustment reason is required")

        if quantity_change == 0:
            raise ValueError("Quantity change cannot be zero")

        if movement_type == "STOCK_IN" and quantity_change < 0:
            raise ValueError("STOCK_IN requires a positive quantity")

        if movement_type == "STOCK_OUT" and quantity_change > 0:
            raise ValueError("STOCK_OUT requires a negative quantity")

        inventory = get_inventory_by_store_and_product(
            db,
            store_id,
            product_id
        )

        if inventory is None:
            if quantity_change < 0:
                raise ValueError("Insufficient inventory")

            inventory = create_inventory(
                db,
                store_id,
                product_id
            )

        new_quantity = inventory.quantity + quantity_change

        if new_quantity < 0:
            raise ValueError("Insufficient inventory")

        updated_inventory = update_inventory_quantity(
            db,
            inventory,
            new_quantity
        )

        movement = create_inventory_movement(
            db,
            store_id,
            product_id,
            movement_type,
            quantity_change,
            created_by,
            adjustment_reason
        )

        db.commit()

        return updated_inventory, movement

    except Exception:
        db.rollback()
        raise


def get_inventory_movement_history_service(
    db: Session,
    store_id: UUID,
    product_id: UUID
) -> list[InventoryMovement]:

    movements = get_inventory_movements(
        db,
        store_id,
        product_id
    )

    return movements

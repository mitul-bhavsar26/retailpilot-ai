
from decimal import Decimal
from uuid import uuid4

import pytest

from app.schemas.inventory import (
    InventoryCreate,
    InventoryMovementCreate
)


def test_valid_inventory():
    inventory = InventoryCreate(
        store_id=uuid4(),
        product_id=uuid4()
    )

    assert inventory.store_id is not None
    assert inventory.product_id is not None


def test_valid_inventory_movement():
    movement = InventoryMovementCreate(
        store_id=uuid4(),
        product_id=uuid4(),
        movement_type="STOCK_IN",
        quantity_change=Decimal("10.000"),
        created_by=uuid4()
    )

    assert movement.movement_type == "STOCK_IN"
    assert movement.quantity_change == Decimal("10.000")


def test_zero_quantity_change_is_invalid():
    with pytest.raises(ValueError):
        InventoryMovementCreate(
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="STOCK_IN",
            quantity_change=Decimal("0.000"),
            created_by=uuid4()
        )


def test_movement_type_cannot_be_empty():
    with pytest.raises(ValueError):
        InventoryMovementCreate(
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="",
            quantity_change=Decimal("5.000"),
            created_by=uuid4()
        )

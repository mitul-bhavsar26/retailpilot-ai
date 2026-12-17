
from decimal import Decimal
from unittest.mock import MagicMock, patch
from uuid import uuid4

import pytest

from app.services.inventory_service import record_inventory_movement


def fake_update_inventory_quantity(db, inventory, new_quantity):
    inventory.quantity = new_quantity
    return inventory


def test_stock_in_successfully():
    db = MagicMock()

    inventory = MagicMock()
    inventory.quantity = Decimal("20.000")

    movement = MagicMock()

    with patch(
        "app.services.inventory_service.get_inventory_by_store_and_product",
        return_value=inventory
    ), patch(
        "app.services.inventory_service.update_inventory_quantity",
        side_effect=fake_update_inventory_quantity
    ), patch(
        "app.services.inventory_service.create_inventory_movement",
        return_value=movement
    ):

        updated_inventory, created_movement = record_inventory_movement(
            db=db,
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="STOCK_IN",
            quantity_change=Decimal("10.000"),
            created_by=uuid4(),
            adjustment_reason=None
        )

    assert updated_inventory.quantity == Decimal("30.000")
    assert created_movement == movement
    db.commit.assert_called_once()


def test_stock_out_successfully():
    db = MagicMock()

    inventory = MagicMock()
    inventory.quantity = Decimal("20.000")

    movement = MagicMock()

    with patch(
        "app.services.inventory_service.get_inventory_by_store_and_product",
        return_value=inventory
    ), patch(
        "app.services.inventory_service.update_inventory_quantity",
        side_effect=fake_update_inventory_quantity
    ), patch(
        "app.services.inventory_service.create_inventory_movement",
        return_value=movement
    ):

        record_inventory_movement(
            db=db,
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="STOCK_OUT",
            quantity_change=Decimal("-5.000"),
            created_by=uuid4(),
            adjustment_reason=None
        )

    assert inventory.quantity == Decimal("15.000")
    db.commit.assert_called_once()


def test_insufficient_inventory_is_rejected():
    db = MagicMock()

    inventory = MagicMock()
    inventory.quantity = Decimal("20.000")

    with patch(
        "app.services.inventory_service.get_inventory_by_store_and_product",
        return_value=inventory
    ):

        with pytest.raises(ValueError, match="Insufficient inventory"):
            record_inventory_movement(
                db=db,
                store_id=uuid4(),
                product_id=uuid4(),
                movement_type="STOCK_OUT",
                quantity_change=Decimal("-25.000"),
                created_by=uuid4(),
                adjustment_reason=None
            )

    db.rollback.assert_called_once()
    db.commit.assert_not_called()


def test_zero_quantity_change_is_rejected():
    db = MagicMock()

    with pytest.raises(ValueError, match="Quantity change cannot be zero"):
        record_inventory_movement(
            db=db,
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="STOCK_IN",
            quantity_change=Decimal("0.000"),
            created_by=uuid4(),
            adjustment_reason=None
        )

    db.rollback.assert_called_once()


def test_invalid_movement_type_is_rejected():
    db = MagicMock()

    with pytest.raises(ValueError, match="Invalid inventory movement type"):
        record_inventory_movement(
            db=db,
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="INVALID",
            quantity_change=Decimal("10.000"),
            created_by=uuid4(),
            adjustment_reason=None
        )

    db.rollback.assert_called_once()


def test_stock_in_creates_inventory_if_missing():
    db = MagicMock()

    new_inventory = MagicMock()
    new_inventory.quantity = Decimal("0.000")

    movement = MagicMock()

    with patch(
        "app.services.inventory_service.get_inventory_by_store_and_product",
        return_value=None
    ), patch(
        "app.services.inventory_service.create_inventory",
        return_value=new_inventory
    ) as create_inventory_mock, patch(
        "app.services.inventory_service.update_inventory_quantity",
        side_effect=fake_update_inventory_quantity
    ), patch(
        "app.services.inventory_service.create_inventory_movement",
        return_value=movement
    ):

        record_inventory_movement(
            db=db,
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="STOCK_IN",
            quantity_change=Decimal("10.000"),
            created_by=uuid4(),
            adjustment_reason=None
        )

    create_inventory_mock.assert_called_once()
    assert new_inventory.quantity == Decimal("10.000")
    db.commit.assert_called_once()


def test_adjustment_with_valid_reason():
    db = MagicMock()

    inventory = MagicMock()
    inventory.quantity = Decimal("20.000")

    movement = MagicMock()

    with patch(
        "app.services.inventory_service.get_inventory_by_store_and_product",
        return_value=inventory
    ), patch(
        "app.services.inventory_service.update_inventory_quantity",
        side_effect=fake_update_inventory_quantity
    ), patch(
        "app.services.inventory_service.create_inventory_movement",
        return_value=movement
    ) as create_movement_mock:

        updated_inventory, created_movement = record_inventory_movement(
            db=db,
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="ADJUSTMENT",
            quantity_change=Decimal("-2.000"),
            created_by=uuid4(),
            adjustment_reason="PHYSICAL_COUNT"
        )

    assert updated_inventory.quantity == Decimal("18.000")
    assert created_movement == movement
    assert create_movement_mock.call_args.args[-1] == "PHYSICAL_COUNT"
    db.commit.assert_called_once()


def test_adjustment_without_reason_is_rejected():
    db = MagicMock()

    with pytest.raises(ValueError, match="Adjustment reason is required"):
        record_inventory_movement(
            db=db,
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="ADJUSTMENT",
            quantity_change=Decimal("-2.000"),
            created_by=uuid4(),
            adjustment_reason=None
        )

    db.rollback.assert_called_once()
    db.commit.assert_not_called()


def test_adjustment_with_blank_reason_is_rejected():
    db = MagicMock()

    with pytest.raises(ValueError, match="Adjustment reason is required"):
        record_inventory_movement(
            db=db,
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="ADJUSTMENT",
            quantity_change=Decimal("-2.000"),
            created_by=uuid4(),
            adjustment_reason="   "
        )

    db.rollback.assert_called_once()
    db.commit.assert_not_called()


def test_stock_in_without_reason_is_allowed():
    db = MagicMock()

    inventory = MagicMock()
    inventory.quantity = Decimal("20.000")

    movement = MagicMock()

    with patch(
        "app.services.inventory_service.get_inventory_by_store_and_product",
        return_value=inventory
    ), patch(
        "app.services.inventory_service.update_inventory_quantity",
        side_effect=fake_update_inventory_quantity
    ), patch(
        "app.services.inventory_service.create_inventory_movement",
        return_value=movement
    ):

        updated_inventory, created_movement = record_inventory_movement(
            db=db,
            store_id=uuid4(),
            product_id=uuid4(),
            movement_type="STOCK_IN",
            quantity_change=Decimal("10.000"),
            created_by=uuid4(),
            adjustment_reason=None
        )

    assert updated_inventory.quantity == Decimal("30.000")
    assert created_movement == movement
    db.commit.assert_called_once()

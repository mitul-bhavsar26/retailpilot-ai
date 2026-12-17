
from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.db.dependencies import DbSession

from app.schemas.inventory import (
    InventoryMovementCreate,
    InventoryMovementResult,
    InventoryMovementResponse,
    InventoryResponse
)

from app.services.inventory_service import (
    record_inventory_movement,
    get_inventory_service,
    get_inventory_movement_history_service
)


router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


@router.get(
    "/{store_id}/{product_id}",
    response_model=InventoryResponse
)
def get_inventory_endpoint(
    store_id: UUID,
    product_id: UUID,
    db: DbSession
):
    inventory = get_inventory_service(
        db,
        store_id,
        product_id
    )

    if inventory is None:
        raise HTTPException(
            status_code=404,
            detail="Inventory not found"
        )

    return inventory


@router.post(
    "/movements",
    response_model=InventoryMovementResult
)
def create_inventory_movement_endpoint(
    movement_data: InventoryMovementCreate,
    db: DbSession
):
    try:
        inventory, movement = record_inventory_movement(
            db=db,
            store_id=movement_data.store_id,
            product_id=movement_data.product_id,
            movement_type=movement_data.movement_type,
            quantity_change=movement_data.quantity_change,
            created_by=movement_data.created_by,
            adjustment_reason=movement_data.adjustment_reason
        )

        return {
            "inventory": inventory,
            "movement": movement
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error


@router.get(
    "/{store_id}/{product_id}/movements",
    response_model=list[InventoryMovementResponse]
)
def get_inventory_movement_history_endpoint(
    store_id: UUID,
    product_id: UUID,
    db: DbSession
):
    movements = get_inventory_movement_history_service(
        db,
        store_id,
        product_id
    )

    return movements

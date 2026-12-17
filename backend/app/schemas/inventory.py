
from uuid import UUID
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class InventoryCreate(BaseModel):
    store_id: UUID
    product_id: UUID


class InventoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    store_id: UUID
    product_id: UUID
    quantity: Decimal


class InventoryMovementCreate(BaseModel):
    store_id: UUID
    product_id: UUID
    movement_type: str = Field(min_length=1, max_length=30)
    quantity_change: Decimal
    created_by: UUID

    @field_validator("quantity_change")
    @classmethod
    def validate_quantity_change(cls, value: Decimal):

        if value == 0:
            raise ValueError("Quantity change cannot be zero")
        return value

class InventoryMovementResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    store_id: UUID
    product_id: UUID
    movement_type: str
    quantity_change: Decimal
    created_by: UUID

class InventoryMovementResult(BaseModel):
    inventory: InventoryResponse
    movement: InventoryMovementResponse
from enum import nonmember
from uuid import UUID
from decimal import Decimal
from datetime import datetime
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
    adjustment_reason: str | None = Field(default=None, max_length=100)

    @field_validator("quantity_change")
    @classmethod
    def validate_quantity_change(cls, value: Decimal):

        if value == 0:
            raise ValueError("Quantity change cannot be zero")
        return value

    @field_validator("adjustment_reason")
    @classmethod
    def validate_adjustment_reason(cls, value: str | None):
        if value is not None:
            value = value.strip()
            return value

    @field_validator("adjustment_reason")
    @classmethod
    def validate_adjustment_reason(cls, value: str | None, info):
        if info.data.get("movement_type") == "ADJUSTMENT":
            if not value:
                raise ValueError("Adjustment reason is required")
            return value

class InventoryMovementResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    store_id: UUID
    product_id: UUID
    movement_type: str
    quantity_change: Decimal
    created_by: UUID
    created_at: datetime
    adjustment_reason: str | None

class InventoryMovementResult(BaseModel):
    inventory: InventoryResponse
    movement: InventoryMovementResponse
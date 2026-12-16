import uuid
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    sku: str | None = Field(default=None, max_length=100)
    barcode: str | None = Field(default=None, max_length=100)
    purchase_price: Decimal | None = Field(default=None, ge=0) #Greater than or equal
    selling_price: Decimal | None = Field(default=None, ge=0) #Greater than or equal


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    sku: str | None
    barcode: str | None
    purchase_price: Decimal | None
    selling_price: Decimal | None

class ProductUpdate(ProductCreate):
    pass
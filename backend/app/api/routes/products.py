
from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.db.dependencies import DbSession
from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)
from app.services.product_service import (
    create_product_service,
    get_all_products_service,
    get_product_by_id_service,
    update_product_service,
    delete_product_service
)


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# Create a product
@router.post("/", response_model=ProductResponse)
def create_product_endpoint(
    product_data: ProductCreate,
    db: DbSession
):
    return create_product_service(
        db,
        product_data.model_dump()
    )


# Get all products
@router.get("/", response_model=list[ProductResponse])
def get_all_products_endpoint(db: DbSession):
    return get_all_products_service(db)


# Get a product by ID
@router.get("/{product_id}", response_model=ProductResponse)
def get_product_by_id_endpoint(
    product_id: UUID,
    db: DbSession
):
    product = get_product_by_id_service(db, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


# Update a product
@router.put("/{product_id}", response_model=ProductResponse)
def update_product_endpoint(
    product_id: UUID,
    product_data: ProductUpdate,
    db: DbSession
):
    updated_product = update_product_service(
        db,
        product_id,
        product_data.model_dump()
    )

    if updated_product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return updated_product

@router.delete("/{product_id}")
def delete_product_endpoint(
    product_id: UUID,
    db: DbSession
):
    deleted = delete_product_service(db, product_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return{
        "message": "Product deleted sucessfully"
    }
from uuid import UUID

from sqlalchemy.orm import Session

from app.repositories.product_repository import (
    create_product,
    get_all_products,
    get_product_by_id,
    update_product,
    delete_product
)



def create_product_service(db: Session, product_data: dict):
    return create_product(db, product_data)


def get_all_products_service(db: Session):
    return get_all_products(db)


def get_product_by_id_service(db: Session, product_id: UUID):
    return get_product_by_id(db, product_id)

def update_product_service(db: Session, product_id: UUID, product_data: dict):
    return update_product(db, product_id, product_data)

def delete_product_service(db: Session, product_id: UUID)-> bool:
    return delete_product(db, product_id)
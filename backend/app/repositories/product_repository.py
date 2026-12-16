import uuid
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.product import Product


def create_product(db: Session, product_data: dict) -> Product:
    new_product = Product(**product_data)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def get_all_products(db: Session) -> list[Product]:
    statement = select(Product)
    result = db.scalars(statement).all()
    return result

def get_product_by_id(db: Session, product_id: uuid.UUID) -> Product | None:
    product = db.get(Product, product_id)
    return product

def update_product(
    db: Session,
    product_id: uuid.UUID,
    product_data: dict
) -> Product | None:

    product = db.get(Product, product_id)

    if product is None:
        return None

    for field, value in product_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)

    return product

def delete_product(db: Session, product_id: uuid.UUID) -> bool:
    product = db.get(Product, product_id)

    if product is None:
        return False

    db.delete(product)
    db.commit()

    return True
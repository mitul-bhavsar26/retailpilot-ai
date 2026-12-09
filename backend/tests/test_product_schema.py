
from decimal import Decimal

from app.schemas.product import ProductCreate


def test_valid_product():
    product = ProductCreate(
        name="Coca Cola",
        sku="CC-001",
        barcode="123456789",
        purchase_price=Decimal("01.00"),
        selling_price=Decimal("01.99")
    )

    print(product.model_dump())


def test_invalid_product():
    try:
        ProductCreate(
            name="",
            purchase_price=Decimal("-100.00")
        )
    except ValueError as error:
        print("Validation failed successfully!")
        print(error)


if __name__ == "__main__":
    test_valid_product()
    test_invalid_product()

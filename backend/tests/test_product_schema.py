
from decimal import Decimal

from app.schemas.product import ProductCreate
import pytest




def test_valid_product():
    product = ProductCreate(
        name="Coca Cola",
        sku="CC-001",
        barcode="123456789",
        purchase_price=Decimal("01.00"),
        selling_price=Decimal("01.99")
    )

    assert product.name == "Coca Cola"
    assert product.sku == "CC-001"
    assert product.purchase_price == Decimal("01.00")

def test_product_name_cannot_be_empty():
    with pytest.raises(ValueError):
        ProductCreate(
            name=""
        )

def test_product_price_cannot_be_negative():
    with pytest.raises(ValueError):
        ProductCreate(
            name="Coca Cola",
            purchase_price=Decimal("-1.00")
        )
def test_product_can_have_optional_fields():

    product = ProductCreate(
        name="Wireless Mouse"
    )
    assert product.sku is None
    assert product.barcode is None
    assert product.purchase_price is None
    assert product.selling_price is None

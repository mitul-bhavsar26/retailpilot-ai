import uuid
from decimal import Decimal

from sqlalchemy import String, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Product(Base):

    __tablename__ = "products"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        server_default="gen_random_uuid()"
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    sku: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    barcode: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    purchase_price: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 2),
        nullable=True
    )

    selling_price: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 2),
        nullable=True
    )

from sqlalchemy import Boolean, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class Product(BaseModel):
    __tablename__ = "products"

    business_id: Mapped[str] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    category_id: Mapped[str] = mapped_column(
        ForeignKey("categories.id"),
        nullable=False,
    )

    brand_id: Mapped[str | None] = mapped_column(
        ForeignKey("brands.id"),
        nullable=True,
    )

    supplier_id: Mapped[str | None] = mapped_column(
        ForeignKey("suppliers.id"),
        nullable=True,
    )

    sku: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    barcode: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    slug: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
    )

    short_description: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    long_description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    unit: Mapped[str] = mapped_column(
        String(20),
        default="Piece",
    )

    tax_rate: Mapped[float] = mapped_column(
        Numeric(5, 2),
        default=18.00,
    )

    track_inventory: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    allow_backorder: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    is_serialized: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    business = relationship(
        "Business",
        back_populates="products",
    )

    category = relationship(
        "Category",
        back_populates="products",
    )

    brand = relationship(
        "Brand",
        back_populates="products",
    )

    supplier = relationship(
        "Supplier",
        back_populates="products",
    )
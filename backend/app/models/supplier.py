"""Model: supplier.py"""
from sqlalchemy import Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class Supplier(BaseModel):
    __tablename__ = "suppliers"

    business_id: Mapped[str] = mapped_column(
        ForeignKey("businesses.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    company_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    contact_person: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    email: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    phone: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    address: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    gst_number: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    website: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    rating: Mapped[int] = mapped_column(
        default=5
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    business = relationship(
        "Business",
        back_populates="suppliers",
    )

    products = relationship(
        "Product",
        back_populates="supplier",
    )

    def __repr__(self):
        return f"<Supplier(company='{self.company_name}')>"
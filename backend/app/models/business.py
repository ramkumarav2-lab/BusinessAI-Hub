from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import BaseModel


class Business(BaseModel):
    __tablename__ = "businesses"

    workspace_id: Mapped[str] = mapped_column(
        ForeignKey("workspaces.id"),
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    business_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    gst_number: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    currency: Mapped[str] = mapped_column(
        String(10),
        default="INR",
    )

    timezone: Mapped[str] = mapped_column(
        String(100),
        default="Asia/Kolkata",
    )

    country: Mapped[str] = mapped_column(
        String(100),
        default="India",
    )

    state: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    city: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    address: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    phone: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    email: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    website: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    logo_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    ai_enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    workspace = relationship(
        "Workspace",
        back_populates="businesses",
    )

    categories = relationship(
        "Category",
        back_populates="business",
        cascade="all, delete-orphan",
    )

    brands = relationship(
        "Brand",
        back_populates="business",
        cascade="all, delete-orphan",
    )

    suppliers = relationship(
        "Supplier",
        back_populates="business",
        cascade="all, delete-orphan",
    )

    products = relationship(
        "Product",
        back_populates="business",
        cascade="all, delete-orphan",
    )
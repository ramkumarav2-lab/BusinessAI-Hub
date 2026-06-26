from sqlalchemy import Boolean
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Workspace(BaseModel):
    __tablename__ = "workspaces"

    company_id: Mapped[str] = mapped_column(
        ForeignKey("companies.id"),
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    business_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    currency: Mapped[str] = mapped_column(
        String(10),
        default="INR",
    )

    timezone: Mapped[str] = mapped_column(
        String(100),
        default="Asia/Kolkata",
    )

    ai_enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    company = relationship(
        "Company",
        back_populates="workspaces",
    )

    businesses = relationship(
        "Business",
        back_populates="workspace",
        cascade="all, delete-orphan",
    )
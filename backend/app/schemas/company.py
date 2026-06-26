from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.schemas.common import TimestampSchema


class CompanyCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=200)
    email: EmailStr
    phone: Optional[str] = None
    industry: Optional[str] = None


class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    industry: Optional[str] = None


class CompanyResponse(TimestampSchema):
    model_config = ConfigDict(from_attributes=True)

    name: str
    email: EmailStr
    phone: Optional[str]
    industry: Optional[str]
    is_active: bool
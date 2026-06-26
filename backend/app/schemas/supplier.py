from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class SupplierCreate(BaseModel):

    company_name: str = Field(..., min_length=2, max_length=200)

    contact_person: Optional[str] = None

    email: Optional[EmailStr] = None

    phone: Optional[str] = None

    address: Optional[str] = None

    gst_number: Optional[str] = None

    website: Optional[str] = None


class SupplierUpdate(BaseModel):

    contact_person: Optional[str] = None

    email: Optional[EmailStr] = None

    phone: Optional[str] = None

    address: Optional[str] = None

    gst_number: Optional[str] = None

    website: Optional[str] = None

    rating: Optional[int] = None

    is_active: Optional[bool] = None


class SupplierResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: str

    business_id: str

    company_name: str

    contact_person: Optional[str]

    email: Optional[EmailStr]

    phone: Optional[str]

    address: Optional[str]

    gst_number: Optional[str]

    website: Optional[str]

    rating: int

    is_active: bool
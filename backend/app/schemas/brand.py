from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class BrandCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    description: Optional[str] = None
    website: Optional[str] = None
    logo_url: Optional[str] = None
    country: Optional[str] = None


class BrandUpdate(BaseModel):
    description: Optional[str] = None
    website: Optional[str] = None
    logo_url: Optional[str] = None
    country: Optional[str] = None
    is_active: Optional[bool] = None


class BrandResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    business_id: str

    name: str
    description: Optional[str]
    website: Optional[str]
    logo_url: Optional[str]
    country: Optional[str]

    is_active: bool
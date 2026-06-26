from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.schemas.common import TimestampSchema


class UserCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(..., min_length=8)


class UserResponse(TimestampSchema):
    model_config = ConfigDict(from_attributes=True)

    company_id: str
    full_name: str
    email: EmailStr
    role: str
    is_active: bool
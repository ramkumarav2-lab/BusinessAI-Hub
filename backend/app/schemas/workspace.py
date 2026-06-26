from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import TimestampSchema


class WorkspaceCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    business_type: str
    currency: str = "INR"
    timezone: str = "Asia/Kolkata"


class WorkspaceResponse(TimestampSchema):
    model_config = ConfigDict(from_attributes=True)

    company_id: str
    name: str
    business_type: str
    currency: str
    timezone: str
    ai_enabled: bool
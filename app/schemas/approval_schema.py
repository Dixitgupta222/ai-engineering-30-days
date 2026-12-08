
from pydantic import BaseModel, Field


class ApprovalCreate(BaseModel):
    lead_id: int = Field(gt=0)
    action: str = Field(min_length=3, max_length=100)


class ApprovalResponse(BaseModel):
    id: int
    lead_id: int
    action: str
    status: str
    reviewed_by: str | None = None

class ApprovalReview(BaseModel):
    reviewed_by: str = Field(min_length=2, max_length=100)
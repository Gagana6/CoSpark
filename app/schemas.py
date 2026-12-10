
from pydantic import BaseModel, Field
from typing import Optional, Any

class TicketRequest(BaseModel):
    ticket_text: str = Field(
        ...,
        min_length=5,
        description="Customer support issue description"
    )

class TicketResponse(BaseModel):
    ticket_type: str
    priority: str

    type_confidence: float
    priority_confidence: float

    confidence: float
    status: str
    review_reason: Optional[str] = None

    recommendation: dict[str, Any]
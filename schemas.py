from typing import Literal, Optional
from pydantic import BaseModel, Field


class SupportResponse(BaseModel):

    answer: str = Field(
        description="Customer-friendly answer"
    )

    intent: Literal[
        "policy",
        "order_status",
        "general",
        "unknown"
    ]

    status: Literal[
        "success",
        "not_found",
        "needs_human",
        "unknown"
    ]

    confidence: float = Field(
        ge=0,
        le=1
    )

    sources: list[str] = Field(
        default_factory=list
    )

    action: Optional[str] = None
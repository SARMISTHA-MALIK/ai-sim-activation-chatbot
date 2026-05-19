"""Response data models."""

from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class Message(BaseModel):
    """Message model."""

    role: str = Field(..., description="Message role (user/assistant)")
    content: str = Field(..., description="Message content")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Message timestamp")


class ChatResponse(BaseModel):
    """Chat response model."""

    session_id: str = Field(..., description="User session ID")
    message: str = Field(..., description="Assistant response")
    sources: List[str] = Field(default=[], description="Document sources used")
    confidence_score: float = Field(
        default=0.0,
        ge=0.0,
        le=1.0,
        description="Response confidence score",
    )
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="Response metadata")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Response timestamp")

    class Config:
        """Pydantic config."""
        json_schema_extra = {
            "example": {
                "session_id": "user_123",
                "message": "I can help you activate your SIM card. Let me gather some information...",
                "sources": ["SIM_Activation_Guide.pdf"],
                "confidence_score": 0.95,
                "metadata": {"processing_time_ms": 250},
            }
        }


class HealthResponse(BaseModel):
    """Health check response model."""

    status: str = Field(..., description="Service status")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Health check timestamp")
    version: str = Field(..., description="Application version")


class ErrorResponse(BaseModel):
    """Error response model."""

    error: str = Field(..., description="Error message")
    code: str = Field(..., description="Error code")
    details: Optional[Dict[str, Any]] = Field(default=None, description="Error details")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Error timestamp")

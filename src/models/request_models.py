"""Request data models."""

from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Chat request model."""

    message: str = Field(..., description="User message", min_length=1)
    session_id: str = Field(..., description="User session ID")
    context: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Additional context for the conversation",
    )
    stream: bool = Field(default=False, description="Stream the response")

    class Config:
        """Pydantic config."""
        json_schema_extra = {
            "example": {
                "message": "I want to activate my new SIM card",
                "session_id": "user_123",
                "context": {
                    "customer_type": "new",
                    "issue_type": "sim_activation",
                },
            }
        }


class DocumentIngestionRequest(BaseModel):
    """Document ingestion request model."""

    file_path: str = Field(..., description="Path to document file")
    document_type: str = Field(..., description="Type of document")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="Document metadata")


class SessionCreateRequest(BaseModel):
    """Session creation request model."""

    user_id: str = Field(..., description="User ID")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="Session metadata")

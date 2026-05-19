"""API routes."""

import logging
from typing import Optional

from fastapi import APIRouter, HTTPException, status

from src.chatbot.chat_manager import ChatManager
from src.chatbot.context_manager import ContextManager
from src.chatbot.validators import InputValidator
from src.llm.bedrock_client import BedrockClient
from src.models.request_models import ChatRequest
from src.models.response_models import ChatResponse, ErrorResponse, HealthResponse
from src.rag.retriever import RAGRetriever

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1", tags=["chat"])

# Initialize managers and clients
chat_manager = ChatManager()
context_manager = ContextManager()
bedrock_client = BedrockClient()
rag_retriever = RAGRetriever()
input_validator = InputValidator()


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Health check endpoint.

    Returns:
        Health status.
    """
    return HealthResponse(
        status="healthy",
        version="0.1.0",
    )


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """Chat endpoint.

    Args:
        request: Chat request.

    Returns:
        Chat response.
    """
    try:
        # Validate inputs
        if not input_validator.validate_message(request.message):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid message",
            )

        if not input_validator.validate_session_id(request.session_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid session ID",
            )

        # Sanitize message
        message = input_validator.sanitize_message(request.message)

        # Create/retrieve session
        chat_manager.create_session(request.session_id)

        # Update context if provided
        if request.context:
            context_manager.update_context(request.session_id, request.context)

        # Add user message
        chat_manager.add_message(request.session_id, "user", message)

        # Retrieve relevant documents
        documents = rag_retriever.retrieve(message, k=4)
        context_text = "\n\n".join([doc.page_content for doc in documents])

        # Generate response
        prompt = f"""Based on the following context, answer the question.

Context:
{context_text}

Question: {message}

Answer:"""

        response_text = bedrock_client.invoke(prompt)

        # Add assistant message
        chat_manager.add_message(request.session_id, "assistant", response_text)

        # Extract sources
        sources = [doc.metadata.get("source", "Unknown") for doc in documents]

        return ChatResponse(
            session_id=request.session_id,
            message=response_text,
            sources=sources,
            confidence_score=0.85,  # Placeholder
        )

    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error processing chat request",
        )


@router.get("/sessions/{session_id}")
async def get_session(session_id: str):
    """Get session information.

    Args:
        session_id: Session ID.

    Returns:
        Session information.
    """
    history = chat_manager.get_conversation_history(session_id)
    context = context_manager.get_context(session_id)

    return {
        "session_id": session_id,
        "message_count": len(history),
        "context": context,
    }


@router.delete("/sessions/{session_id}")
async def delete_session(session_id: str):
    """Delete a session.

    Args:
        session_id: Session ID.

    Returns:
        Deletion confirmation.
    """
    chat_manager.clear_session(session_id)
    context_manager.clear_context(session_id)

    return {"message": f"Session {session_id} deleted"}

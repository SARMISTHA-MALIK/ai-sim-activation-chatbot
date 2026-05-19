"""Tests for chatbot module."""

import pytest

from src.chatbot.chat_manager import ChatManager
from src.chatbot.context_manager import ContextManager
from src.chatbot.validators import InputValidator


@pytest.fixture
def chat_manager():
    """Chat manager fixture."""
    return ChatManager()


@pytest.fixture
def context_manager():
    """Context manager fixture."""
    return ContextManager()


def test_chat_manager_create_session(chat_manager):
    """Test creating a chat session."""
    session_id = "test_session"
    chat_manager.create_session(session_id)
    assert session_id in chat_manager.sessions


def test_chat_manager_add_message(chat_manager):
    """Test adding messages to session."""
    session_id = "test_session"
    chat_manager.create_session(session_id)
    chat_manager.add_message(session_id, "user", "Hello")

    history = chat_manager.get_conversation_history(session_id)
    assert len(history) == 1
    assert history[0].role == "user"
    assert history[0].content == "Hello"


def test_context_manager_set_get(context_manager):
    """Test setting and getting context."""
    session_id = "test_session"
    context = {"issue_type": "sim_activation"}

    context_manager.set_context(session_id, context)
    retrieved_context = context_manager.get_context(session_id)

    assert retrieved_context == context


def test_input_validator_message():
    """Test message validation."""
    assert InputValidator.validate_message("Hello") is True
    assert InputValidator.validate_message("") is False
    assert InputValidator.validate_message(None) is False


def test_input_validator_session_id():
    """Test session ID validation."""
    assert InputValidator.validate_session_id("valid_id") is True
    assert InputValidator.validate_session_id("") is False
    assert InputValidator.validate_session_id(None) is False


def test_input_sanitizer():
    """Test message sanitization."""
    message = "  Hello World  "
    sanitized = InputValidator.sanitize_message(message)
    assert sanitized == "Hello World"

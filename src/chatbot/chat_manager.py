"""Chat conversation manager."""

import logging
from datetime import datetime, timedelta
from typing import List, Optional

from src.models.response_models import Message

logger = logging.getLogger(__name__)


class ChatManager:
    """Manage chat conversations."""

    def __init__(
        self,
        max_history: int = 10,
        session_timeout: int = 3600,
    ):
        """Initialize chat manager.

        Args:
            max_history: Maximum conversation history to keep.
            session_timeout: Session timeout in seconds.
        """
        self.max_history = max_history
        self.session_timeout = session_timeout
        self.sessions = {}

    def create_session(self, session_id: str) -> None:
        """Create a new chat session.

        Args:
            session_id: Session ID.
        """
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                "messages": [],
                "created_at": datetime.utcnow(),
                "last_activity": datetime.utcnow(),
            }
            logger.info(f"Created new session: {session_id}")

    def add_message(
        self,
        session_id: str,
        role: str,
        content: str,
    ) -> None:
        """Add message to session.

        Args:
            session_id: Session ID.
            role: Message role (user/assistant).
            content: Message content.
        """
        if session_id not in self.sessions:
            self.create_session(session_id)

        message = Message(role=role, content=content)
        self.sessions[session_id]["messages"].append(message)
        self.sessions[session_id]["last_activity"] = datetime.utcnow()

        # Keep only recent messages
        if len(self.sessions[session_id]["messages"]) > self.max_history:
            self.sessions[session_id]["messages"] = self.sessions[session_id]["messages"][
                -self.max_history :
            ]

        logger.info(f"Added {role} message to session: {session_id}")

    def get_conversation_history(
        self,
        session_id: str,
    ) -> List[Message]:
        """Get conversation history for a session.

        Args:
            session_id: Session ID.

        Returns:
            List of messages.
        """
        if session_id not in self.sessions:
            return []

        self._check_session_timeout(session_id)
        return self.sessions[session_id]["messages"]

    def clear_session(self, session_id: str) -> None:
        """Clear a chat session.

        Args:
            session_id: Session ID.
        """
        if session_id in self.sessions:
            del self.sessions[session_id]
            logger.info(f"Cleared session: {session_id}")

    def _check_session_timeout(self, session_id: str) -> None:
        """Check if session has timed out.

        Args:
            session_id: Session ID.
        """
        if session_id not in self.sessions:
            return

        last_activity = self.sessions[session_id]["last_activity"]
        if datetime.utcnow() - last_activity > timedelta(seconds=self.session_timeout):
            self.clear_session(session_id)
            logger.info(f"Session timed out: {session_id}")

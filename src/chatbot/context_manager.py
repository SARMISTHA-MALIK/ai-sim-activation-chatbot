"""Context management for conversations."""

import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


class ContextManager:
    """Manage conversation context."""

    def __init__(self):
        """Initialize context manager."""
        self.contexts = {}

    def set_context(
        self,
        session_id: str,
        context: Dict[str, Any],
    ) -> None:
        """Set context for a session.

        Args:
            session_id: Session ID.
            context: Context data.
        """
        self.contexts[session_id] = context
        logger.info(f"Set context for session: {session_id}")

    def get_context(
        self,
        session_id: str,
    ) -> Dict[str, Any]:
        """Get context for a session.

        Args:
            session_id: Session ID.

        Returns:
            Context data.
        """
        return self.contexts.get(session_id, {})

    def update_context(
        self,
        session_id: str,
        updates: Dict[str, Any],
    ) -> None:
        """Update context for a session.

        Args:
            session_id: Session ID.
            updates: Context updates.
        """
        if session_id not in self.contexts:
            self.contexts[session_id] = {}

        self.contexts[session_id].update(updates)
        logger.info(f"Updated context for session: {session_id}")

    def clear_context(self, session_id: str) -> None:
        """Clear context for a session.

        Args:
            session_id: Session ID.
        """
        if session_id in self.contexts:
            del self.contexts[session_id]
            logger.info(f"Cleared context for session: {session_id}")

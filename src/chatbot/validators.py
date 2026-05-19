"""Input validation utilities."""

import logging
from typing import Optional

logger = logging.getLogger(__name__)


class InputValidator:
    """Validate user inputs."""

    @staticmethod
    def validate_message(message: str, min_length: int = 1) -> bool:
        """Validate user message.

        Args:
            message: User message.
            min_length: Minimum message length.

        Returns:
            True if valid, False otherwise.
        """
        if not isinstance(message, str):
            logger.warning("Message is not a string")
            return False

        if len(message.strip()) < min_length:
            logger.warning(f"Message too short: {len(message)}")
            return False

        return True

    @staticmethod
    def validate_session_id(session_id: str) -> bool:
        """Validate session ID.

        Args:
            session_id: Session ID.

        Returns:
            True if valid, False otherwise.
        """
        if not isinstance(session_id, str):
            logger.warning("Session ID is not a string")
            return False

        if len(session_id.strip()) == 0:
            logger.warning("Session ID is empty")
            return False

        return True

    @staticmethod
    def sanitize_message(message: str) -> str:
        """Sanitize user message.

        Args:
            message: User message.

        Returns:
            Sanitized message.
        """
        # Remove leading/trailing whitespace
        message = message.strip()
        # Limit message length
        max_length = 5000
        if len(message) > max_length:
            message = message[:max_length]
        return message

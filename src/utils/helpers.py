"""Helper utility functions."""

import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


def flatten_dict(d: Dict[str, Any], parent_key: str = "", sep: str = ".") -> Dict[str, Any]:
    """Flatten a nested dictionary.

    Args:
        d: Dictionary to flatten.
        parent_key: Parent key prefix.
        sep: Separator for nested keys.

    Returns:
        Flattened dictionary.
    """
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def format_text_for_display(text: str, max_length: int = 100) -> str:
    """Format text for display.

    Args:
        text: Text to format.
        max_length: Maximum length.

    Returns:
        Formatted text.
    """
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text

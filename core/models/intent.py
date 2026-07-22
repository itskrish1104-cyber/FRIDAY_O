"""
===============================================================================

FRIDAY OS

Intent Model

Represents a parsed user intent.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class Intent:
    """
    Parsed user command.

    Example:
        "open chrome"

    becomes

        action = "open"
        target = "chrome"
    """

    action: str = ""

    target: str = ""

    source: str = "text"

    confidence: float = 1.0

    parameters: dict[str, Any] = field(default_factory=dict)

    raw_input: str = ""

    valid: bool = True
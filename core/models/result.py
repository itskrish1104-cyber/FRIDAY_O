"""
===============================================================================

FRIDAY OS

Execution Result

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class Result:
    """
    Result of a completed action.
    """

    success: bool = False

    message: str = ""

    data: dict[str, Any] = field(default_factory=dict)

    error: str | None = None
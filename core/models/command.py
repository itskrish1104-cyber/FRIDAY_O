"""
===============================================================================

FRIDAY OS

Raw Command

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Command:
    """
    Raw user input before parsing.
    """

    text: str

    source: str = "text"
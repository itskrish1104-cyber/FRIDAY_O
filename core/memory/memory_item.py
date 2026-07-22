"""
###############################################################################
#
# FRIDAY OS
#
# Memory Item
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class MemoryItem:

    key: str

    value: object

    created_at: datetime = field(
        default_factory=datetime.now
    )
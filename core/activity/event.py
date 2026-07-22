"""
===============================================================================

FRIDAY OS V6

Activity Event

Represents one activity detected by FRIDAY.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(slots=True)
class ActivityEvent:

    ###########################################################################
    # Core
    ###########################################################################

    timestamp: datetime = field(default_factory=datetime.now)

    category: str = ""

    action: str = ""

    source: str = ""

    title: str = ""

    details: dict[str, Any] = field(default_factory=dict)

    ###########################################################################
    # Display
    ###########################################################################

    def summary(self) -> str:

        if self.title:

            return f"{self.action}: {self.title}"

        return self.action

    ###########################################################################
    # Serialization
    ###########################################################################

    def to_dict(self):

        return {

            "timestamp": self.timestamp.isoformat(),

            "category": self.category,

            "action": self.action,

            "source": self.source,

            "title": self.title,

            "details": self.details,

        }
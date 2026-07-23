"""
###############################################################################
#
# FRIDAY OS
#
# Brain State
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass(slots=True)
class BrainState:
    """
    Stores the current cognitive state of FRIDAY.
    """

    user_input: str = ""

    normalized_input: str = ""

    detected_language: str = "en"

    confidence: float = 1.0

    intent: str = "general"

    capability: str = "general"

    requires_ai: bool = False

    requires_internet: bool = False

    requires_memory: bool = False

    requires_tools: bool = False

    plan: list[Any] = field(default_factory=list)

    conversation_id: str = ""

    message_id: str = ""

    created_at: datetime = field(default_factory=datetime.utcnow)

    metadata: dict[str, Any] = field(default_factory=dict)

    def reset(self) -> None:

        self.user_input = ""

        self.normalized_input = ""

        self.detected_language = "en"

        self.confidence = 1.0

        self.intent = "general"

        self.capability = "general"

        self.requires_ai = False

        self.requires_internet = False

        self.requires_memory = False

        self.requires_tools = False

        self.plan.clear()

        self.metadata.clear()
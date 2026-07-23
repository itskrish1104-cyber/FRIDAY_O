"""
###############################################################################
#
# FRIDAY OS
#
# Classification Result
#
# Structured output from the AI Intent Classifier.
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


###############################################################################
# Classification Result
###############################################################################

@dataclass(slots=True)
class ClassificationResult:
    """
    Structured understanding of the user's request.
    """

    ###########################################################################
    # Intent
    ###########################################################################

    action: str = "UNKNOWN"

    target: str = ""

    parameters: dict[str, Any] = field(default_factory=dict)

    ###########################################################################
    # AI Confidence
    ###########################################################################

    confidence: float = 0.0

    ###########################################################################
    # Brain
    ###########################################################################

    capability: str = "general"

    ###########################################################################
    # Execution
    ###########################################################################

    requires_ai: bool = False

    requires_tools: bool = False

    requires_memory: bool = False

    requires_internet: bool = False

    ###########################################################################
    # Planner
    ###########################################################################

    reasoning: str = ""

    notes: list[str] = field(default_factory=list)

    ###########################################################################
    # Validation
    ###########################################################################

    @property
    def is_valid(self) -> bool:

        return self.action.upper() != "UNKNOWN"
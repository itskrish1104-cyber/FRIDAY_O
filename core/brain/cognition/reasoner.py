"""
###############################################################################
#
# FRIDAY OS
#
# Reasoning Engine
#
# Decides HOW FRIDAY should solve a request.
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field

from enum import Enum

from core.brain.cognition.mode_manager import (
    Capability,
    ModeManager,
)


###############################################################################
# Reasoning Strategy
###############################################################################

class ReasoningStrategy(Enum):

    DIRECT = "direct"

    AI = "ai"

    INTERNET = "internet"

    TOOLS = "tools"

    MEMORY = "memory"

    PLANNING = "planning"

    HYBRID = "hybrid"


###############################################################################
# Decision
###############################################################################

@dataclass(slots=True)
class ReasoningDecision:

    strategy: ReasoningStrategy

    capabilities: list[Capability] = field(default_factory=list)

    requires_ai: bool = False

    requires_memory: bool = False

    requires_tools: bool = False

    requires_internet: bool = False

    requires_planning: bool = False

    ask_for_clarification: bool = False

    confidence: float = 1.0

    notes: list[str] = field(default_factory=list)


###############################################################################
# Reasoner
###############################################################################

class Reasoner:

    """
    The brain of FRIDAY.

    Determines HOW a request should be solved.

    It never executes anything.

    It only makes decisions.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.mode_manager = ModeManager()

    ###########################################################################
    # Decide
    ###########################################################################

    def decide(

        self,

        text: str,

    ) -> ReasoningDecision:

        mode = self.mode_manager.detect(text)

        capabilities = mode.capabilities

        decision = ReasoningDecision(

            strategy=ReasoningStrategy.DIRECT,

            capabilities=capabilities,

            confidence=mode.confidence,

        )

        #######################################################################
        # Research
        #######################################################################

        if Capability.RESEARCH in capabilities:

            decision.strategy = ReasoningStrategy.HYBRID

            decision.requires_ai = True

            decision.requires_internet = True

            decision.notes.append(

                "Research requires live internet."

            )

        #######################################################################
        # Programming
        #######################################################################

        if Capability.PROGRAMMING in capabilities:

            decision.requires_ai = True

            decision.notes.append(

                "Programming requires advanced reasoning."

            )

        #######################################################################
        # Mathematics
        #######################################################################

        if Capability.MATHEMATICS in capabilities:

            decision.requires_ai = True

            decision.notes.append(

                "Mathematical reasoning enabled."

            )

        #######################################################################
        # 3D
        #######################################################################

        if Capability.ARTIST_3D in capabilities:

            decision.requires_ai = True

            decision.requires_tools = True

            decision.notes.append(

                "3D tools may be required."

            )

        #######################################################################
        # Writing
        #######################################################################

        if Capability.WRITING in capabilities:

            decision.requires_ai = True

        #######################################################################
        # Education
        #######################################################################

        if Capability.EDUCATION in capabilities:

            decision.requires_ai = True

        #######################################################################
        # Support
        #######################################################################

        if Capability.SUPPORT in capabilities:

            decision.requires_ai = True

            decision.requires_memory = True

            decision.notes.append(

                "Use supportive communication."

            )

        #######################################################################
        # Automation
        #######################################################################

        if Capability.AUTOMATION in capabilities:

            decision.requires_planning = True

            decision.requires_tools = True

            decision.requires_ai = True

        #######################################################################
        # Long Requests
        #######################################################################

        if len(text.split()) > 25:

            decision.requires_planning = True

            decision.notes.append(

                "Long request detected."

            )

        #######################################################################
        # Complex Request
        #######################################################################

        if len(capabilities) >= 3:

            decision.strategy = ReasoningStrategy.HYBRID

            decision.requires_ai = True

            decision.requires_planning = True

            decision.notes.append(

                "Multiple expert capabilities detected."

            )

        return decision
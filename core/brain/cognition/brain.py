"""
###############################################################################
#
# FRIDAY OS
#
# Brain
#
# Master Cognitive Orchestrator
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from core.brain.cognition.brain_state import BrainState
from core.brain.cognition.mode_manager import ModeManager
from core.brain.cognition.reasoner import (
    Reasoner,
    ReasoningDecision,
)


###############################################################################
# Brain Result
###############################################################################

@dataclass(slots=True)
class BrainResult:
    """
    Output produced by the Brain.

    The Assistant will use this to decide
    what happens next.
    """

    state: BrainState

    decision: ReasoningDecision


###############################################################################
# Brain
###############################################################################

class Brain:

    """
    FRIDAY's Cognitive Orchestrator.

    Responsibilities

    • Understand request
    • Detect capabilities
    • Decide reasoning strategy
    • Build cognitive state

    Responsibilities NOT included

    • Execute tools
    • Call AI
    • Search Internet
    • Open applications
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.mode_manager = ModeManager()

        self.reasoner = Reasoner()

    ###########################################################################
    # Process
    ###########################################################################

    def process(

        self,

        user_input: str,

    ) -> BrainResult:

        #######################################################################
        # Create Brain State
        #######################################################################

        state = BrainState()

        state.user_input = user_input

        state.normalized_input = user_input.lower().strip()

        #######################################################################
        # Detect Capabilities
        #######################################################################

        mode = self.mode_manager.detect(

            state.normalized_input

        )

        #######################################################################
        # Reason
        #######################################################################

        decision = self.reasoner.decide(

            state.normalized_input

        )

        #######################################################################
        # Update State
        #######################################################################

        if decision.capabilities:

            state.capability = (

                decision.capabilities[0].value

            )

        state.confidence = decision.confidence

        state.requires_ai = decision.requires_ai

        state.requires_tools = decision.requires_tools

        state.requires_memory = decision.requires_memory

        state.requires_internet = (

            decision.requires_internet

        )

        state.plan = list(

            decision.notes

        )

        #######################################################################
        # Return
        #######################################################################

        return BrainResult(

            state=state,

            decision=decision,

        )

    ###########################################################################
    # Debug
    ###########################################################################

    def inspect(

        self,

        user_input: str,

    ) -> dict[str, Any]:

        result = self.process(

            user_input

        )

        return {

            "input": result.state.user_input,

            "capability": result.state.capability,

            "confidence": result.state.confidence,

            "requires_ai": result.state.requires_ai,

            "requires_tools": result.state.requires_tools,

            "requires_memory": result.state.requires_memory,

            "requires_internet": result.state.requires_internet,

            "strategy": result.decision.strategy.value,

            "notes": result.decision.notes,

        }


###############################################################################
# Singleton
###############################################################################

brain = Brain()
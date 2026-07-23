"""
###############################################################################
#
# FRIDAY OS
#
# AI Manager
#
# Central interface for all AI providers.
#
###############################################################################
"""

from __future__ import annotations

from core.ai.providers.ollama_provider import OllamaProvider


###############################################################################
# AI Manager
###############################################################################


class AIManager:

    """
    Central AI interface.

    The rest of FRIDAY never communicates directly
    with Ollama, OpenAI, Gemini, etc.

    Everything goes through AIManager.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        #######################################################################
        # Current Provider
        #######################################################################

        self.provider = OllamaProvider()

    ###########################################################################
    # Chat
    ###########################################################################

    def chat(
        self,
        prompt: str,
    ) -> str:
        """
        General conversation.
        """

        return self.provider.chat(
            prompt
        )

    ###########################################################################
    # Generate
    ###########################################################################

    def generate(
        self,
        prompt: str,
    ) -> str:
        """
        Generic AI generation.

        Used by:

        • Intent Classifier
        • Planner
        • Reasoner
        • Code Generator
        • Future Brain modules
        """

        return self.chat(
            prompt
        )

    ###########################################################################
    # Provider
    ###########################################################################

    @property
    def current_provider(
        self,
    ) -> str:

        return self.provider.__class__.__name__
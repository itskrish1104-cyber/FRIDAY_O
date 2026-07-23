"""
###############################################################################
#
# FRIDAY OS
#
# AI Intent Classifier
#
###############################################################################
"""

from __future__ import annotations

from core.ai.ai_manager import AIManager

from core.brain.classifier.prompt_builder import PromptBuilder
from core.brain.classifier.json_parser import JSONParser
from core.brain.classifier.classification_result import (
    ClassificationResult,
)


###############################################################################
# AI Intent Classifier
###############################################################################


class AIIntentClassifier:
    """
    Converts natural language into a structured ClassificationResult.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(
        self,
        ai_manager: AIManager,
    ):

        self.ai = ai_manager

        self.prompt_builder = PromptBuilder()

        self.json_parser = JSONParser()

    ###########################################################################
    # Classify
    ###########################################################################

    def classify(
        self,
        user_input: str,
    ) -> ClassificationResult:

        #######################################################################
        # Build Prompt
        #######################################################################

        prompt = self.prompt_builder.build(
            user_input,
        )

        #######################################################################
        # Ask AI
        #######################################################################

        response = self.ai.generate(
            prompt,
        )

        #######################################################################
        # Parse JSON
        #######################################################################

        result = self.json_parser.parse(
            response,
        )

        #######################################################################
        # Return
        #######################################################################

        return result
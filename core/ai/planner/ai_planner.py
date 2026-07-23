"""
###############################################################################
#
# FRIDAY OS
#
# AI Planner
#
###############################################################################
"""

from __future__ import annotations

from core.ai.ai_manager import AIManager
from core.ai.functions.action_parser import AIActionParser
from core.ai.planner.prompt_builder import PromptBuilder
from core.ai.planner.response_cleaner import ResponseCleaner


class AIPlanner:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.ai = AIManager()

        self.prompt = PromptBuilder()

        self.cleaner = ResponseCleaner()

        self.parser = AIActionParser()

    ###########################################################################
    # Plan
    ###########################################################################

    def plan(
        self,
        command: str,
    ):

        prompt = self.prompt.build(command)

        response = self.ai.chat(prompt)

        response = self.cleaner.clean(response)

        return self.parser.parse(response)
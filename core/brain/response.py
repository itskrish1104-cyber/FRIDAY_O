"""
###############################################################################
#
# FRIDAY OS
#
# Response Builder
#
# Converts execution results into user-friendly responses.
#
###############################################################################
"""

from __future__ import annotations

from core.models.result import Result


###############################################################################
# Response Builder
###############################################################################

class ResponseBuilder:

    """
    Responsible for generating all responses shown to the user.

    Controllers never speak directly.
    """

    def __init__(self):

        self.language = "en"

        self.personality = "friday"

    ###########################################################################
    # Settings
    ###########################################################################

    def set_language(
        self,
        language: str,
    ):

        self.language = language.lower()

    def set_personality(
        self,
        personality: str,
    ):

        self.personality = personality

    ###########################################################################
    # Build Response
    ###########################################################################

    def build(
        self,
        result: Result,
    ) -> str:

        if self.language == "hi":
            return self._build_hindi(result)

        return self._build_english(result)

    ###########################################################################
    # English
    ###########################################################################

    def _build_english(
        self,
        result: Result,
    ) -> str:

        if result.success:

            return f"✅ {result.message}"

        return f"❌ {result.message}"

    ###########################################################################
    # Hindi
    ###########################################################################

    def _build_hindi(
        self,
        result: Result,
    ) -> str:

        if result.success:

            return f"✅ {result.message}"

        return f"❌ {result.message}"
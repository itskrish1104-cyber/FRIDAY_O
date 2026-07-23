"""
###############################################################################
#
# FRIDAY OS
#
# JSON Parser
#
# Converts AI JSON into ClassificationResult.
#
###############################################################################
"""

from __future__ import annotations

import json

from core.brain.classifier.classification_result import (
    ClassificationResult,
)


###############################################################################
# JSON Parser
###############################################################################

class JSONParser:
    """
    Parses and validates AI classifier responses.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._defaults = {

            "action": "UNKNOWN",

            "target": "",

            "parameters": {},

            "capability": "general",

            "confidence": 0.0,

            "requires_ai": False,

            "requires_tools": False,

            "requires_memory": False,

            "requires_internet": False,

            "reasoning": "",

            "notes": [],

        }

    ###########################################################################
    # Parse
    ###########################################################################

    def parse(
        self,
        text: str,
    ) -> ClassificationResult:

        text = text.strip()

        #######################################################################
        # Remove Markdown
        #######################################################################

        if text.startswith("```"):

            lines = text.splitlines()

            lines = [

                line

                for line in lines

                if not line.startswith("```")

            ]

            text = "\n".join(lines)

        #######################################################################
        # Decode JSON
        #######################################################################

        try:

            data = json.loads(text)

        except Exception:

            return ClassificationResult()

        #######################################################################
        # Apply Defaults
        #######################################################################

        for key, value in self._defaults.items():

            data.setdefault(

                key,

                value,

            )

        #######################################################################
        # Validation
        #######################################################################

        if not isinstance(

            data["parameters"],

            dict,

        ):

            data["parameters"] = {}

        if not isinstance(

            data["notes"],

            list,

        ):

            data["notes"] = []

        #######################################################################
        # Result
        #######################################################################

        return ClassificationResult(

            action=str(

                data["action"]

            ).upper(),

            target=str(

                data["target"]

            ),

            parameters=data["parameters"],

            capability=str(

                data["capability"]

            ),

            confidence=float(

                data["confidence"]

            ),

            requires_ai=bool(

                data["requires_ai"]

            ),

            requires_tools=bool(

                data["requires_tools"]

            ),

            requires_memory=bool(

                data["requires_memory"]

            ),

            requires_internet=bool(

                data["requires_internet"]

            ),

            reasoning=str(

                data["reasoning"]

            ),

            notes=list(

                data["notes"]

            ),

        )
"""
###############################################################################
#
# FRIDAY OS
#
# AI Intent Converter
#
###############################################################################
"""

from __future__ import annotations

from core.models.intent import Intent
from core.constants.actions import Action
from core.ai.functions.function_schema import AIFunction


class AIIntentConverter:

    """
    Converts AI-generated functions into
    normal Intent objects understood by
    the existing Planner.
    """

    ###########################################################################
    # Convert
    ###########################################################################

    def convert(
        self,
        function: AIFunction,
    ) -> Intent:

        action_map = {

            "mkdir": Action.CREATE,

            "create_file": Action.CREATE,

            "open_app": Action.OPEN,

            "close_app": Action.CLOSE,

            "open_url": Action.OPEN,

            "search_web": Action.SEARCH,

        }

        parameters = dict(function.parameters)

        if function.action == "mkdir":

            parameters["type"] = "folder"

        elif function.action == "create_file":

            parameters["type"] = "file"

        return Intent(

            action=action_map.get(

                function.action,

                Action.UNKNOWN,

            ),

            target=function.target,

            parameters=parameters,

            valid=True,

        )
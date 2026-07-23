"""
###############################################################################
#
# FRIDAY OS
#
# AI Action Parser
#
###############################################################################
"""

from __future__ import annotations

import json

from core.ai.functions.function_schema import AIFunction


class AIActionParser:

    ###########################################################################
    # Parse
    ###########################################################################

    def parse(
        self,
        text: str,
    ) -> list[AIFunction]:

        try:

            data = json.loads(text)

        except Exception:

            return []

        tasks = []

        for item in data.get(
            "tasks",
            [],
        ):

            tasks.append(

                AIFunction(

                    action=item.get(
                        "action",
                        "",
                    ),

                    target=item.get(
                        "target",
                        "",
                    ),

                    parameters=item.get(
                        "parameters",
                        {},
                    ),

                )

            )

        return tasks
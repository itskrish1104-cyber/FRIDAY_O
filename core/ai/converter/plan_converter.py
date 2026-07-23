"""
###############################################################################
#
# FRIDAY OS
#
# AI Plan Converter
#
###############################################################################
"""

from __future__ import annotations

from core.brain.plan import Plan
from core.ai.functions.function_schema import AIFunction


class AIPlanConverter:

    """
    Converts AI functions into Plans.
    """

    ###########################################################################
    # Convert
    ###########################################################################

    def convert(
        self,
        function: AIFunction,
    ) -> Plan:

        return Plan(

            action=function.action,

            target=function.target,

            parameters=function.parameters,

        )
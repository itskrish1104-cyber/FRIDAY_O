"""
###############################################################################
#
# FRIDAY OS
#
# Executor
#
# Executes execution plans.
#
###############################################################################
"""

from __future__ import annotations

import time

from core.models.result import Result


class Executor:

    """
    Executes a Plan by locating the correct controller
    from the Registry.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, registry):

        self.registry = registry

    ###########################################################################
    # Execute
    ###########################################################################

    def execute(self, plan) -> Result:

        start_time = time.perf_counter()

        controller = self.registry.get_controller(
            plan.controller
        )

        if controller is None:

            return Result(
                success=False,
                message=f"Controller '{plan.controller}' not registered."
            )

        method = getattr(
            controller,
            plan.method,
            None
        )

        if method is None:

            return Result(
                success=False,
                message=f"Method '{plan.method}' not found."
            )

        try:

            result = method(
                plan.target,
                **plan.parameters
            )

            execution_time = (
                time.perf_counter() - start_time
            )

            result.data["execution_time"] = execution_time

            return result

        except Exception as e:

            return Result(
                success=False,
                message="Execution failed.",
                error=str(e)
            )
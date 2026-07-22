"""
###############################################################################
#
# FRIDAY OS
#
# Router
#
# Routes an execution plan to the correct controller.
#
###############################################################################
"""

from __future__ import annotations

from core.models.result import Result


class Router:

    def __init__(self):

        self.controllers = {}

    ###########################################################################
    # Register Controller
    ###########################################################################

    def register(self, name: str, controller):

        self.controllers[name] = controller

    ###########################################################################
    # Execute Plan
    ###########################################################################

    def execute(self, plan):

        controller = self.controllers.get(plan.controller)

        if controller is None:

            return Result(
                success=False,
                message=f"Controller '{plan.controller}' not found.",
            )

        method = getattr(controller, plan.method, None)

        if method is None:

            return Result(
                success=False,
                message=f"Method '{plan.method}' not found.",
            )

        return method(
            plan.target,
            **plan.parameters
        )
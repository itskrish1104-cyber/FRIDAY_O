"""
###############################################################################
#
# FRIDAY OS
#
# Planner
#
# Converts an Intent into an execution plan.
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field

from core.constants.actions import Action
from core.constants.controllers import Controller
from core.models.intent import Intent
from core.resolver.target_resolver import TargetResolver


###############################################################################
# Execution Plan
###############################################################################

@dataclass(slots=True)
class Plan:

    controller: Controller

    method: str

    target: str

    parameters: dict = field(default_factory=dict)

    requires_internet: bool = False

    requires_confirmation: bool = False


###############################################################################
# Planner
###############################################################################

class Planner:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.resolver = TargetResolver()

    ###########################################################################
    # Helper
    ###########################################################################

    def _plan(
        self,
        controller: Controller,
        method: str,
        intent: Intent,
        *,
        requires_internet: bool = False,
        requires_confirmation: bool = False,
    ) -> Plan:

        return Plan(
            controller=controller,
            method=method,
            target=intent.target,
            parameters=dict(intent.parameters),
            requires_internet=requires_internet,
            requires_confirmation=requires_confirmation,
        )

    ###########################################################################
    # Create Plan
    ###########################################################################

    def create_plan(
        self,
        intent: Intent,
    ) -> Plan:

        action = intent.action

        #######################################################################
        # OPEN
        #######################################################################

        if action == Action.OPEN:

            if self.resolver.resolve_website(intent.target):

                return self._plan(
                    Controller.BROWSER,
                    "open",
                    intent,
                )

            if self.resolver.resolve_app(intent.target):

                return self._plan(
                    Controller.APP,
                    "open",
                    intent,
                )

        #######################################################################
        # CLOSE
        #######################################################################

        if action == Action.CLOSE:

            return self._plan(
                Controller.APP,
                "close",
                intent,
            )

        #######################################################################
        # SEARCH
        #######################################################################

        if action == Action.SEARCH:

            return self._plan(
                Controller.BROWSER,
                "search",
                intent,
                requires_internet=True,
            )

        #######################################################################
        # PLAY
        #######################################################################

        if action == Action.PLAY:

            return self._plan(
                Controller.MEDIA,
                "play",
                intent,
            )

        #######################################################################
        # STOP
        #######################################################################

        if action == Action.STOP:

            return self._plan(
                Controller.MEDIA,
                "stop",
                intent,
            )

        #######################################################################
        # CREATE
        #######################################################################

        if action == Action.CREATE:

            item_type = intent.parameters.get("type")

            if item_type == "folder":

                return self._plan(
                    Controller.FILE,
                    "create_folder",
                    intent,
                )

            if item_type == "file":

                return self._plan(
                    Controller.FILE,
                    "create_file",
                    intent,
                )

        #######################################################################
        # SYSTEM
        #######################################################################

        if action == Action.SHUTDOWN:

            return self._plan(
                Controller.SYSTEM,
                "shutdown",
                intent,
                requires_confirmation=True,
            )

        if action == Action.RESTART:

            return self._plan(
                Controller.SYSTEM,
                "restart",
                intent,
                requires_confirmation=True,
            )

        if action == Action.LOCK:

            return self._plan(
                Controller.SYSTEM,
                "lock",
                intent,
            )

        #######################################################################
        # UNKNOWN
        #######################################################################

        return self._plan(
            Controller.ASSISTANT,
            "unknown",
            intent,
        )
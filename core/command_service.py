"""
===============================================================================

FRIDAY OS V6

Command Service

Central command dispatcher.

===============================================================================
"""

from __future__ import annotations

from core.event_bus import event_bus


class CommandService:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, application):

        self.application = application

        self.commands = {}

        self.running = False

    ###########################################################################
    # Initialize
    ###########################################################################

    def initialize(self):

        self.running = True

        event_bus.subscribe(

            "command",

            self.execute,

        )

        self.register(

            "shutdown",

            self.application.shutdown,

        )

    ###########################################################################
    # Register
    ###########################################################################

    def register(

        self,

        name,

        callback,

    ):

        self.commands[name.lower()] = callback

    ###########################################################################
    # Execute
    ###########################################################################

    def execute(

        self,

        payload,

    ):

        if not payload:

            return

        if isinstance(payload, str):

            name = payload.lower()

            args = []

        else:

            name = payload.get("command", "").lower()

            args = payload.get("args", [])

        callback = self.commands.get(name)

        if callback is None:

            event_bus.publish(

                "notify",

                {

                    "title": "Command",

                    "message": f"Unknown command: {name}",

                    "level": "warning",

                },

            )

            return

        try:

            callback(*args)

        except Exception as error:

            event_bus.publish(

                "notify",

                {

                    "title": "Command Error",

                    "message": str(error),

                    "level": "error",

                },

            )

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        pass

    ###########################################################################
    # Shutdown
    ###########################################################################

    def shutdown(self):

        self.running = False

        event_bus.unsubscribe(

            "command",

            self.execute,

        )
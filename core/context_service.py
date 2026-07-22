"""
===============================================================================

FRIDAY OS V6

Context Service

Tracks the user's current working context.

===============================================================================
"""

from __future__ import annotations

from core.event_bus import event_bus


class ContextService:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, application):

        self.application = application

        self.hub = application.data_hub()

        self.running = False

        self.current_app = "Desktop"

        self.current_window = ""

        self.current_project = ""

        self.current_file = ""

        self.workspace = ""

    ###########################################################################
    # Initialize
    ###########################################################################

    def initialize(self):

        self.running = True

        self.publish()

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        if not self.running:

            return

        ###############################################################
        # Active Window
        ###############################################################

        active = self.hub.get(

            "window.active",

            "Desktop",

        )

        if active != self.current_app:

            self.current_app = active

            event_bus.publish(

                "context.changed",

                active,

            )

        ###############################################################
        # Publish
        ###############################################################

        self.publish()

    ###########################################################################
    # Publish
    ###########################################################################

    def publish(self):

        self.hub.set(

            "context.app",

            self.current_app,

        )

        self.hub.set(

            "context.window",

            self.current_window,

        )

        self.hub.set(

            "context.project",

            self.current_project,

        )

        self.hub.set(

            "context.file",

            self.current_file,

        )

        self.hub.set(

            "context.workspace",

            self.workspace,

        )

    ###########################################################################
    # Shutdown
    ###########################################################################

    def shutdown(self):

        self.running = False
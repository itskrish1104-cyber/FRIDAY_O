"""
===============================================================================

FRIDAY OS V6

AI Service

Central Intelligence Layer

Receives information from the DataHub and publishes intelligent
AI state back into the DataHub.

===============================================================================
"""

from __future__ import annotations

from core.event_bus import event_bus


class AIService:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, application):

        self.application = application

        self.hub = application.data_hub()

        self.running = False

        self.status = "Offline"
        self.mode = "Idle"
        self.task = "Waiting"
        self.confidence = 100
        self.suggestion = "System Ready."

        self.last_cpu = 0
        self.last_battery = 100
        self.last_network = True

    ###########################################################################
    # Initialize
    ###########################################################################

    def initialize(self):

        self.running = True

        self.status = "Ready"

        self.mode = "Monitoring"

        self.task = "Watching System"

        self.publish()

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        if not self.running:

            return

        cpu = self.hub.get("system.cpu", 0)

        ram = self.hub.get("system.memory", 0)

        battery = self.hub.get("battery.percent", 100)

        charging = self.hub.get("battery.charging", False)

        connected = self.hub.get("network.connected", True)

        active = self.hub.get("window.active", "Desktop")

        ###############################################################
        # Default
        ###############################################################

        self.mode = "Monitoring"

        self.task = f"Using {active}"

        self.confidence = 99

        self.suggestion = "System operating normally."

        ###############################################################
        # CPU
        ###############################################################

        if cpu > 90:

            self.suggestion = (
                "High CPU usage detected."
            )

        ###############################################################
        # RAM
        ###############################################################

        elif ram > 90:

            self.suggestion = (
                "Memory usage is very high."
            )

        ###############################################################
        # Battery
        ###############################################################

        elif battery < 20 and not charging:

            self.suggestion = (
                "Battery is running low."
            )

        ###############################################################
        # Network
        ###############################################################

        elif not connected:

            self.suggestion = (
                "No network connection."
            )

        ###############################################################
        # Publish
        ###############################################################

        self.publish()

    ###########################################################################
    # Publish
    ###########################################################################

    def publish(self):

        self.hub.set("ai.status", self.status)

        self.hub.set("ai.mode", self.mode)

        self.hub.set("ai.task", self.task)

        self.hub.set("ai.confidence", self.confidence)

        self.hub.set("ai.suggestion", self.suggestion)

    ###########################################################################
    # Ask
    ###########################################################################

    def ask(

        self,

        prompt: str,

    ):

        """
        Future LLM entry point.
        """

        print(prompt)

    ###########################################################################
    # Execute
    ###########################################################################

    def execute(

        self,

        action: str,

    ):

        """
        Future automation entry point.
        """

        print(action)

    ###########################################################################
    # Shutdown
    ###########################################################################

    def shutdown(self):

        self.running = False

        self.status = "Offline"

        self.publish()
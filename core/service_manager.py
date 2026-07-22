"""
===============================================================================

FRIDAY OS V6

Service Manager

Initializes, manages and shuts down all background services.

===============================================================================
"""

from __future__ import annotations

from core.service_registry import service_registry
from core.ai_service import AIService
from core.context_service import ContextService
from core.command_service import CommandService


class ServiceManager:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, application):

        self.application = application

        #
        # Local Service Cache
        #

        self.services: dict[str, object] = {}

    ###########################################################################
    # Initialize
    ###########################################################################

    def initialize(self):

        print("=" * 60)
        print("Initializing Services...")
        print("=" * 60)

        #
        # Core Services
        #

        self.register(

            "ai",

            AIService(

                self.application,

            ),

        )

        self.register(

    "context",

    ContextService(

        self.application,

    ),

)
        

        self.register(

    "commands",

    CommandService(

        self.application,

    ),

)

        #
        # Future Services
        #

        # self.register("voice", VoiceService(self.application))
        # self.register("context", ContextService(self.application))
        # self.register("notification", NotificationService(self.application))
        # self.register("memory", MemoryService(self.application))
        # self.register("automation", AutomationService(self.application))

        #
        # Initialize every registered service
        #

        for name, service in self.services.items():

            if hasattr(service, "initialize"):

                print(f"Starting {name}...")

                service.initialize()

        print("=" * 60)
        print(f"{len(self.services)} service(s) running.")
        print("Services Ready.")
        print("=" * 60)

    ###########################################################################
    # Register
    ###########################################################################

    def register(

        self,

        name,

        service,

    ):

        if name in self.services:

            raise ValueError(

                f"Service '{name}' already registered."

            )

        self.services[name] = service

        if not service_registry.exists(name):

            service_registry.register(

                name,

                service,

            )

    ###########################################################################
    # Get
    ###########################################################################

    def get(

        self,

        name,

    ):

        return self.services.get(name)

    ###########################################################################
    # Exists
    ###########################################################################

    def exists(

        self,

        name,

    ):

        return name in self.services

    ###########################################################################
    # Remove
    ###########################################################################

    def remove(

        self,

        name,

    ):

        service = self.services.pop(

            name,

            None,

        )

        if service_registry.exists(name):

            service_registry.remove(

                name,

            )

        return service

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        """
        Called every frame/tick.
        """

        for service in self.services.values():

            if hasattr(service, "update"):

                service.update()

    ###########################################################################
    # Shutdown
    ###########################################################################

    def shutdown(self):

        print("=" * 60)
        print("Stopping Services...")
        print("=" * 60)

        for name, service in list(self.services.items()):

            if hasattr(service, "shutdown"):

                print(f"Stopping {name}...")

                service.shutdown()

        self.services.clear()

        service_registry.clear()

        print("=" * 60)
        print("Services Stopped.")
        print("=" * 60)
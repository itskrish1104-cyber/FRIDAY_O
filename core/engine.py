"""
===============================================================================

FRIDAY OS

File: engine.py

Purpose:
Owns the EngineContext and coordinates startup/shutdown.

===============================================================================
"""

from __future__ import annotations

from core.context import EngineContext


class Engine:

    """
    Central FRIDAY Engine.

    Creates and owns the EngineContext.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.context = EngineContext.create()

        self._running = False

    ###########################################################################
    # Properties
    ###########################################################################

    @property
    def event_bus(self):

        return self.context.event_bus

    @property
    def data_hub(self):

        return self.context.data_hub

    @property
    def scheduler(self):

        return self.context.scheduler

    @property
    def registry(self):

        return self.context.registry

    @property
    def performance(self):

        return self.context.performance

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        if self._running:

            return

        self.scheduler.start()

        self._running = True

    ###########################################################################
    # Stop
    ###########################################################################

    def stop(self):

        if not self._running:

            return

        self.scheduler.stop()

        self._running = False

    ###########################################################################
    # Status
    ###########################################################################

    @property
    def running(self):

        return self._running

    ###########################################################################
    # Snapshot
    ###########################################################################

    def snapshot(self):

        return {

            "running": self.running,

            "performance": self.performance.snapshot(),

            "services": self.registry.names(),

            "data": self.data_hub.snapshot(),

        }
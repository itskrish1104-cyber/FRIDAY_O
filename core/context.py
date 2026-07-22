"""
===============================================================================

FRIDAY OS

File: context.py

Purpose:
Central dependency container for the FRIDAY Engine.

Every service receives the same Context instance.

Nothing should import global engine objects directly.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass

from core.event_bus import EventBus
from core.data_hub import DataHub
from core.scheduler import Scheduler
from core.service_registry import ServiceRegistry
from core.performance_monitor import PerformanceMonitor


@dataclass(slots=True)
class EngineContext:

    """
    Dependency container.

    Owns every core engine component.
    """

    event_bus: EventBus

    data_hub: DataHub

    scheduler: Scheduler

    registry: ServiceRegistry

    performance: PerformanceMonitor

    ###########################################################################
    # Factory
    ###########################################################################

    @classmethod
    def create(cls):

        """
        Create a complete engine context.
        """

        return cls(

            event_bus=EventBus(),

            data_hub=DataHub(),

            scheduler=Scheduler(),

            registry=ServiceRegistry(),

            performance=PerformanceMonitor(),

        )
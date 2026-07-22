"""
===============================================================================

FRIDAY OS V6

Boot Sequence

Contains the ordered list of startup tasks.

===============================================================================
"""

from __future__ import annotations

from typing import Callable

from core.boot.boot_task import BootTask


###############################################################################
# Dummy Initialization Functions
#
# These are temporary.
# They will later be replaced with the real subsystem initialization methods.
###############################################################################

def initialize_window() -> bool:
    return True


def initialize_theme() -> bool:
    return True


def initialize_renderer() -> bool:
    return True


def initialize_event_bus() -> bool:
    return True


def initialize_performance_monitor() -> bool:
    return True


def initialize_memory() -> bool:
    return True


def initialize_voice() -> bool:
    return True


def initialize_ai() -> bool:
    return True


def initialize_workspace() -> bool:
    return True


def initialize_home_scene() -> bool:
    return True


###############################################################################
# Boot Sequence
###############################################################################

BOOT_SEQUENCE: list[BootTask] = [

    BootTask(
        name="Window Manager",
        description="Creating application window...",
        callback=initialize_window,
    ),

    BootTask(
        name="Theme Engine",
        description="Loading UI theme...",
        callback=initialize_theme,
    ),

    BootTask(
        name="Rendering Engine",
        description="Preparing rendering pipeline...",
        callback=initialize_renderer,
    ),

    BootTask(
        name="Event Bus",
        description="Registering event system...",
        callback=initialize_event_bus,
    ),

    BootTask(
        name="Performance Monitor",
        description="Starting performance monitor...",
        callback=initialize_performance_monitor,
    ),

    BootTask(
        name="Memory Engine",
        description="Loading memory...",
        callback=initialize_memory,
    ),

    BootTask(
        name="Voice Engine",
        description="Loading voice engine...",
        callback=initialize_voice,
    ),

    BootTask(
        name="AI Core",
        description="Initializing AI core...",
        callback=initialize_ai,
    ),

    BootTask(
        name="Workspace",
        description="Building workspace...",
        callback=initialize_workspace,
    ),

    BootTask(
        name="Home Scene",
        description="Preparing home interface...",
        callback=initialize_home_scene,
    ),

]
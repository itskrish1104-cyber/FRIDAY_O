"""
===============================================================================

FRIDAY OS

Global System State

Single source of truth.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field


###############################################################################
# Memory
###############################################################################

@dataclass
class MemoryState:

    percent: float = 0.0

    used: float = 0.0

    total: float = 0.0


###############################################################################
# Network
###############################################################################

@dataclass
class NetworkState:

    upload: float = 0.0

    download: float = 0.0


###############################################################################
# Battery
###############################################################################

@dataclass
class BatteryState:

    percent: float = 0.0

    charging: bool = False


###############################################################################
# Activity
###############################################################################

@dataclass
class ActivityState:

    active_app: str = "Unknown"

    active_window: str = ""

    current_file: str = ""

    terminal_command: str = ""


###############################################################################
# AI
###############################################################################

@dataclass
class AIState:

    mode: str = "READY"

    listening: bool = False

    speaking: bool = False


###############################################################################
# System
###############################################################################

@dataclass
class SystemState:

    cpu: float = 0.0

    disk: float = 0.0

    memory: MemoryState = field(default_factory=MemoryState)

    battery: BatteryState = field(default_factory=BatteryState)

    network: NetworkState = field(default_factory=NetworkState)

    activity: ActivityState = field(default_factory=ActivityState)

    ai: AIState = field(default_factory=AIState)
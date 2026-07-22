"""
===============================================================================

FRIDAY OS V6

Render State

Immutable snapshot passed to every render layer.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass

from PySide6.QtCore import QSize


@dataclass(slots=True)
class RenderState:

    ###########################################################################
    # Window
    ###########################################################################

    width: int
    height: int
    size: QSize

    ###########################################################################
    # Time
    ###########################################################################

    dt: float
    elapsed: float

    ###########################################################################
    # Animation
    ###########################################################################

    phase: float

    radar_angle: float

    orbit_angle: float

    pulse: float

    ###########################################################################
    # Reactor
    ###########################################################################

    reactor_rotation: float

    outer_ring: float

    middle_ring: float

    inner_ring: float

    ###########################################################################
    # System
    ###########################################################################

    cpu: float

    gpu: float

    ram_percent: float

    ram_used: float

    ram_total: float

    disk: float

    battery: int

    charging: bool

    upload: float

    download: float

    ###########################################################################
    # AI
    ###########################################################################

    ai_state: str

    voice_active: bool

    listening: bool

    speaking: bool

    ###########################################################################
    # Activity
    ###########################################################################

    active_app: str

    current_project: str

    current_file: str

    git_branch: str

    browser_tabs: int

    music_playing: bool

    ###########################################################################
    # Quality
    ###########################################################################

    low_power: bool

    fps: float
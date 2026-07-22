"""
===============================================================================

FRIDAY OS V6

Reactor Theme

Central styling and constants for the reactor.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass

from PySide6.QtGui import QColor


@dataclass(frozen=True)
class ReactorTheme:

    ###########################################################################
    # Colors
    ###########################################################################

    BACKGROUND = QColor(8, 12, 18)

    GRID = QColor(0, 255, 170, 32)

    GRID_BRIGHT = QColor(0, 255, 170, 70)

    REACTOR = QColor(0, 255, 170)

    REACTOR_GLOW = QColor(0, 255, 170, 100)

    NODE = QColor(0, 255, 170)

    NODE_GLOW = QColor(0, 255, 170, 80)

    TEXT = QColor(210, 255, 245)

    WARNING = QColor(255, 180, 0)

    DANGER = QColor(255, 70, 70)

    ###########################################################################
    # Sizes
    ###########################################################################

    GRID_SPACING = 40

    OUTER_RADIUS = 220

    INNER_RADIUS = 120

    CORE_RADIUS = 40

    NODE_RADIUS = 5

    ###########################################################################
    # Animation
    ###########################################################################

    ROTATION_SPEED = 30.0

    PULSE_SPEED = 2.0

    PULSE_AMPLITUDE = 5.0

    ###########################################################################
    # Timing
    ###########################################################################

    TARGET_FPS = 60

    FRAME_INTERVAL = 16
"""
===============================================================================

FRIDAY OS

Fonts

Central font manager.

===============================================================================
"""

from __future__ import annotations

import platform

from PySide6.QtGui import QFont


class Fonts:
    """
    Global font palette.
    """

    # ======================================================================
    # Platform
    # ======================================================================

    SYSTEM = platform.system()

    if SYSTEM == "Windows":
        FAMILY = "Segoe UI"
        CONSOLE_FAMILY = "Consolas"

    elif SYSTEM == "Darwin":
        FAMILY = "SF Pro Display"
        CONSOLE_FAMILY = "Menlo"

    else:
        FAMILY = "Noto Sans"
        CONSOLE_FAMILY = "JetBrains Mono"

    # ======================================================================
    # Sizes
    # ======================================================================

    TITLE_SIZE = 18

    HEADING_SIZE = 16

    SUBTITLE_SIZE = 12

    BODY_SIZE = 11

    SMALL_SIZE = 10

    CAPTION_SIZE = 9

    BUTTON_SIZE = 11

    CONSOLE_SIZE = 10

    # ======================================================================
    # Weights
    # ======================================================================

    LIGHT = QFont.Light

    NORMAL = QFont.Normal

    MEDIUM = QFont.Medium

    DEMI = QFont.DemiBold

    BOLD = QFont.Bold

    # ======================================================================
    # Fonts
    # ======================================================================

    TITLE = QFont(FAMILY, TITLE_SIZE, BOLD)

    HEADING = QFont(FAMILY, HEADING_SIZE, DEMI)

    SUBTITLE = QFont(FAMILY, SUBTITLE_SIZE)

    BODY = QFont(FAMILY, BODY_SIZE)

    SMALL = QFont(FAMILY, SMALL_SIZE)

    CAPTION = QFont(FAMILY, CAPTION_SIZE)

    BUTTON = QFont(FAMILY, BUTTON_SIZE, DEMI)

    CONSOLE = QFont(CONSOLE_FAMILY, CONSOLE_SIZE)

    # ======================================================================
    # Helpers
    # ======================================================================

    @classmethod
    def family(cls):
        return cls.FAMILY

    @classmethod
    def console_family(cls):
        return cls.CONSOLE_FAMILY
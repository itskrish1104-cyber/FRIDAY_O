"""
===============================================================================

FRIDAY OS

Theme

Central Theme Manager.

This is the ONLY interface widgets should use.

===============================================================================
"""

from __future__ import annotations

from ui.theme.colors import Colors
from ui.theme.fonts import Fonts
from ui.theme.spacing import Spacing


class Theme:
    """
    Global Theme Interface.
    """

    # ======================================================================
    # Theme Info
    # ======================================================================

    NAME = "FRIDAY Dark"
    VERSION = "1.0.0"

    # ======================================================================
    # Theme Objects
    # ======================================================================

    colors = Colors
    fonts = Fonts
    spacing = Spacing

    # ======================================================================
    # Color Aliases
    # ======================================================================

    WINDOW_BG = Colors.WINDOW_BG

    PANEL_BG = Colors.PANEL_BG
    PANEL_BG_LIGHT = Colors.PANEL_BG_LIGHT
    CARD_BG = Colors.CARD_BG

    BORDER = Colors.BORDER
    BORDER_LIGHT = Colors.BORDER_LIGHT

    ACCENT = Colors.ACCENT

    GLOW = Colors.GLOW
    SHADOW = Colors.SHADOW

    SUCCESS = Colors.SUCCESS
    WARNING = Colors.WARNING
    ERROR = Colors.ERROR
    DISABLED = Colors.DISABLED

    TEXT = Colors.TEXT
    SUBTEXT = Colors.SUBTEXT
    TEXT_DISABLED = Colors.TEXT_DISABLED

    DIVIDER = Colors.DIVIDER

    HOVER = Colors.HOVER
    PRESSED = Colors.PRESSED
    SELECTION = Colors.SELECTION

     # ======================================================================
# Spacing Aliases
# ======================================================================

    RADIUS = Spacing.RADIUS

    SMALL_MARGIN = Spacing.small_margin()
    MARGIN = Spacing.margin()
    LARGE_MARGIN = Spacing.large_margin()

    SMALL_PADDING = Spacing.small_padding()
    PADDING = Spacing.padding()
    LARGE_PADDING = Spacing.large_padding()

    HEADER_SPACING = Spacing.header_spacing()
    CONTENT_SPACING = Spacing.content_spacing()
    SECTION_SPACING = Spacing.section_spacing()
    GRID_SPACING = Spacing.grid_spacing()

# ======================================================================
# Font Aliases
# ======================================================================

    TITLE_FONT = Fonts.TITLE
    HEADING_FONT = Fonts.HEADING
    SUBTITLE_FONT = Fonts.SUBTITLE

    BODY_FONT = Fonts.BODY
    SMALL_FONT = Fonts.SMALL
    CAPTION_FONT = Fonts.CAPTION

    BUTTON_FONT = Fonts.BUTTON
    CONSOLE_FONT = Fonts.CONSOLE

# ======================================================================
# Scale
# ======================================================================
    # ======================================================================
    # Scale
    # ======================================================================

    @classmethod
    def set_scale(cls, scale: float):
        """
        Set global UI scale.
        """
        cls.spacing.scale(scale)

    @classmethod
    def scale(cls) -> float:
        """
        Current UI scale.
        """
        return cls.spacing.SCALE

    # ======================================================================
    # Spacing Helpers
    # ======================================================================

    @classmethod
    def margin(cls) -> int:
        return cls.spacing.margin()

    @classmethod
    def small_margin(cls) -> int:
        return cls.spacing.small_margin()

    @classmethod
    def large_margin(cls) -> int:
        return cls.spacing.large_margin()

    @classmethod
    def padding(cls) -> int:
        return cls.spacing.padding()

    @classmethod
    def small_padding(cls) -> int:
        return cls.spacing.small_padding()

    @classmethod
    def large_padding(cls) -> int:
        return cls.spacing.large_padding()

    @classmethod
    def content_spacing(cls) -> int:
        return cls.spacing.content_spacing()

    @classmethod
    def header_spacing(cls) -> int:
        return cls.spacing.header_spacing()

    @classmethod
    def section_spacing(cls) -> int:
        return cls.spacing.section_spacing()

    @classmethod
    def grid_spacing(cls) -> int:
        return cls.spacing.grid_spacing()

    # ======================================================================
    # Theme Application
    # ======================================================================

    @classmethod
    def apply(cls, app):
        """
        Apply the global FRIDAY theme.
        """

        from ui.theme.stylesheet import Stylesheet

        app.setStyleSheet(
            Stylesheet.build()
        )
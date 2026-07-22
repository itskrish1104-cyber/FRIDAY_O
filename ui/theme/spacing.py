"""
===============================================================================

FRIDAY OS

Spacing

Central spacing system for the entire UI.

Every widget should obtain spacing values from this file.

===============================================================================
"""

from __future__ import annotations


class Spacing:
    """
    Global spacing system.
    """

    # =======================================================================
    # Global Scale
    # =======================================================================

    SCALE = 1.0

    ###############################################################################
# Radius
###############################################################################

    RADIUS = 18

    # =======================================================================
    # Base Values
    # =======================================================================

    _SMALL = 8
    _MEDIUM = 12
    _DEFAULT = 16
    _LARGE = 24

    # =======================================================================
    # Margins
    # =======================================================================

    @classmethod
    def small_margin(cls) -> int:
        return int(cls._SMALL * cls.SCALE)

    @classmethod
    def margin(cls) -> int:
        return int(cls._DEFAULT * cls.SCALE)

    @classmethod
    def large_margin(cls) -> int:
        return int(cls._LARGE * cls.SCALE)

    # =======================================================================
    # Padding
    # =======================================================================

    @classmethod
    def small_padding(cls) -> int:
        return int(cls._SMALL * cls.SCALE)

    @classmethod
    def padding(cls) -> int:
        return int(14 * cls.SCALE)

    @classmethod
    def large_padding(cls) -> int:
        return int(20 * cls.SCALE)

    # =======================================================================
    # Layout
    # =======================================================================

    @classmethod
    def content_spacing(cls) -> int:
        return int(12 * cls.SCALE)

    @classmethod
    def header_spacing(cls) -> int:
        return int(6 * cls.SCALE)

    @classmethod
    def section_spacing(cls) -> int:
        return int(18 * cls.SCALE)

    @classmethod
    def grid_spacing(cls) -> int:
        return int(14 * cls.SCALE)

    # =======================================================================
    # Helpers
    # =======================================================================

    @classmethod
    def scale(cls, value: float):
        cls.SCALE = max(0.5, float(value))

    @classmethod
    def reset(cls):
        cls.SCALE = 1.0
"""
===============================================================================

FRIDAY OS

Effects

Reusable visual effects for every widget.

Animation logic belongs in animations.py.

===============================================================================
"""

from __future__ import annotations

from typing import Optional

from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QWidget,
    QGraphicsDropShadowEffect,
)

from ui.theme.theme import Theme


class Effects:
    """
    Global visual effects.

    Every widget should reuse these helpers instead of
    creating graphics effects manually.
    """

    # ======================================================================
    # Defaults
    # ======================================================================

    DEFAULT_BLUR = 24

    DEFAULT_GLOW = 36

    DEFAULT_X_OFFSET = 0

    DEFAULT_Y_OFFSET = 6

    # ======================================================================
    # Current Effect
    # ======================================================================

    @staticmethod
    def effect(widget: QWidget) -> Optional[QGraphicsDropShadowEffect]:
        """
        Return the widget's graphics effect if it is a
        QGraphicsDropShadowEffect.
        """

        effect = widget.graphicsEffect()

        if isinstance(effect, QGraphicsDropShadowEffect):
            return effect

        return None

    # ======================================================================
    # Has Effect
    # ======================================================================

    @staticmethod
    def has_effect(widget: QWidget) -> bool:
        """
        Returns True if the widget already has a
        QGraphicsDropShadowEffect.
        """

        return Effects.effect(widget) is not None

    # ======================================================================
    # Drop Shadow
    # ======================================================================

    @staticmethod
    def drop_shadow(
        widget: QWidget,
        blur: int = DEFAULT_BLUR,
        x: int = DEFAULT_X_OFFSET,
        y: int = DEFAULT_Y_OFFSET,
        color: QColor = Theme.SHADOW,
    ) -> QGraphicsDropShadowEffect:
        """
        Apply a standard drop shadow.
        """

        shadow = QGraphicsDropShadowEffect(widget)

        shadow.setBlurRadius(blur)

        shadow.setOffset(x, y)

        shadow.setColor(color)

        widget.setGraphicsEffect(shadow)

        return shadow

    # ======================================================================
    # Glow Shadow
    # ======================================================================

    @staticmethod
    def glow_shadow(
        widget: QWidget,
        blur: int = DEFAULT_GLOW,
        color: QColor = Theme.GLOW,
    ) -> QGraphicsDropShadowEffect:
        """
        Apply a centered glow.
        """

        glow = QGraphicsDropShadowEffect(widget)

        glow.setBlurRadius(blur)

        glow.setOffset(0, 0)

        glow.setColor(color)

        widget.setGraphicsEffect(glow)

        return glow

    # ======================================================================
    # Card Shadow
    # ======================================================================

    @staticmethod
    def card_shadow(widget: QWidget) -> QGraphicsDropShadowEffect:
        """
        Shadow preset for cards.
        """

        return Effects.drop_shadow(
            widget,
            blur=20,
            x=0,
            y=5,
            color=Theme.SHADOW,
        )

    # ======================================================================
    # Panel Shadow
    # ======================================================================

    @staticmethod
    def panel_shadow(widget: QWidget) -> QGraphicsDropShadowEffect:
        """
        Shadow preset for large panels.
        """

        return Effects.drop_shadow(
            widget,
            blur=30,
            x=0,
            y=8,
            color=Theme.SHADOW,
        )

    # ======================================================================
    # Update Shadow
    # ======================================================================

    @staticmethod
    def update_shadow(
        widget: QWidget,
        *,
        blur: Optional[int] = None,
        x: Optional[int] = None,
        y: Optional[int] = None,
        color: Optional[QColor] = None,
    ) -> Optional[QGraphicsDropShadowEffect]:
        """
        Update an existing shadow instead of creating
        a new one.
        """

        shadow = Effects.effect(widget)

        if shadow is None:
            return None

        if blur is not None:
            shadow.setBlurRadius(blur)

        if x is not None or y is not None:

            shadow.setOffset(
                x if x is not None else shadow.xOffset(),
                y if y is not None else shadow.yOffset(),
            )

        if color is not None:
            shadow.setColor(color)

        return shadow

    # ======================================================================
    # Clear
    # ======================================================================

    @staticmethod
    def clear(widget: QWidget) -> None:
        """
        Remove every graphics effect from the widget.
        """

        widget.setGraphicsEffect(None)
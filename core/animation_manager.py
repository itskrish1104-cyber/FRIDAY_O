"""
===============================================================================

FRIDAY OS V6

Animation Manager

Central animation controller.

All UI animations should go through this manager.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import QEasingCurve
from PySide6.QtCore import QPoint
from PySide6.QtCore import QPropertyAnimation
from PySide6.QtCore import QParallelAnimationGroup

from PySide6.QtWidgets import QGraphicsOpacityEffect


class AnimationManager:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._animations = []

    ###########################################################################
    # Fade
    ###########################################################################

    def fade(

        self,

        widget,

        start,

        end,

        duration=220,

    ):

        effect = widget.graphicsEffect()

        if not isinstance(effect, QGraphicsOpacityEffect):

            effect = QGraphicsOpacityEffect(widget)

            widget.setGraphicsEffect(effect)

        animation = QPropertyAnimation(

            effect,

            b"opacity",

        )

        animation.setStartValue(start)

        animation.setEndValue(end)

        animation.setDuration(duration)

        animation.setEasingCurve(

            QEasingCurve.OutCubic

        )

        self._keep(animation)

        animation.start()

        return animation

    ###########################################################################
    # Slide
    ###########################################################################

    def slide(

        self,

        widget,

        start,

        end,

        duration=250,

    ):

        animation = QPropertyAnimation(

            widget,

            b"pos",

        )

        animation.setStartValue(

            QPoint(*start)

        )

        animation.setEndValue(

            QPoint(*end)

        )

        animation.setDuration(duration)

        animation.setEasingCurve(

            QEasingCurve.OutCubic

        )

        self._keep(animation)

        animation.start()

        return animation

    ###########################################################################
    # Fade + Slide
    ###########################################################################

    def fade_slide(

        self,

        widget,

        start_pos,

        end_pos,

        duration=260,

    ):

        effect = widget.graphicsEffect()

        if not isinstance(effect, QGraphicsOpacityEffect):

            effect = QGraphicsOpacityEffect(widget)

            widget.setGraphicsEffect(effect)

        opacity = QPropertyAnimation(

            effect,

            b"opacity",

        )

        opacity.setStartValue(0)

        opacity.setEndValue(1)

        opacity.setDuration(duration)

        opacity.setEasingCurve(

            QEasingCurve.OutCubic

        )

        position = QPropertyAnimation(

            widget,

            b"pos",

        )

        position.setStartValue(

            QPoint(*start_pos)

        )

        position.setEndValue(

            QPoint(*end_pos)

        )

        position.setDuration(duration)

        position.setEasingCurve(

            QEasingCurve.OutCubic

        )

        group = QParallelAnimationGroup()

        group.addAnimation(opacity)

        group.addAnimation(position)

        self._keep(group)

        group.start()

        return group

    ###########################################################################
    # Keep Alive
    ###########################################################################

    def _keep(

        self,

        animation,

    ):

        self._animations.append(animation)

        animation.finished.connect(

            lambda: self._cleanup(animation)

        )

    ###########################################################################
    # Cleanup
    ###########################################################################

    def _cleanup(

        self,

        animation,

    ):

        if animation in self._animations:

            self._animations.remove(animation)
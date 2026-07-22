"""
===============================================================================

FRIDAY OS

Animations

Reusable Qt animations.

Every widget should use this library instead of creating
its own QPropertyAnimation objects.

===============================================================================
"""

from __future__ import annotations

from typing import Callable, Optional
from PySide6.QtCore import (
    QObject,
    QPauseAnimation,
)

from PySide6.QtCore import (
    QEasingCurve,
    QPoint,
    QRect,
    QParallelAnimationGroup,
    QPropertyAnimation,
    QSequentialAnimationGroup,
)

from PySide6.QtWidgets import (
    QWidget,
    QGraphicsDropShadowEffect,
    QGraphicsOpacityEffect,
)

###############################################################################
# Animation Defaults
###############################################################################

FAST = 120

DEFAULT = 250

SLOW = 450

EASING = QEasingCurve.OutCubic

class Animations:

        ###########################################################################
    # Store Animation
    ###########################################################################

    @staticmethod
    def _store(
        widget: QWidget,
        animation,
    ):

        if not hasattr(widget, "_animations"):

            widget._animations = []

        widget._animations.append(animation)

        animation.finished.connect(
            lambda: widget._animations.remove(animation)
            if animation in widget._animations
            else None
        )


            ###########################################################################
    # Animate Property
    ###########################################################################

    @staticmethod
    def animate(
        target,
        property_name: bytes,
        start,
        end,
        *,
        duration: int = DEFAULT,
        easing=EASING,
        finished: Optional[Callable] = None,
    ) -> QPropertyAnimation:

        animation = QPropertyAnimation(
            target,
            property_name,
            target,
        )

        animation.setDuration(duration)

        animation.setStartValue(start)

        animation.setEndValue(end)

        animation.setEasingCurve(easing)

        if finished is not None:

            animation.finished.connect(finished)

        animation.start()

        if isinstance(target, QWidget):

            Animations._store(target, animation)

        return animation
        ###########################################################################
    # Parallel
    ###########################################################################

    @staticmethod
    def parallel(*animations):

        group = QParallelAnimationGroup()

        for animation in animations:

            group.addAnimation(animation)

        group.start()

        return group
        ###########################################################################
    # Sequential
    ###########################################################################

    @staticmethod
    def sequential(*animations):

        group = QSequentialAnimationGroup()

        for animation in animations:

            group.addAnimation(animation)

        group.start()

        return group
    
        ###########################################################################
    # Stop
    ###########################################################################

    @staticmethod
    def stop(animation):

        if animation is not None:

            animation.stop()

        ###########################################################################
    # Stop All
    ###########################################################################

    @staticmethod
    def stop_all(widget: QWidget):

        if not hasattr(widget, "_animations"):

            return

        for animation in widget._animations:

            animation.stop()

        widget._animations.clear()

        ###########################################################################
    # Opacity Effect
    ###########################################################################

    @staticmethod
    def opacity_effect(
        widget: QWidget,
    ) -> QGraphicsOpacityEffect:
        """
        Returns the widget's opacity effect.
        Creates one if it does not already exist.
        """

        effect = widget.graphicsEffect()

        if isinstance(effect, QGraphicsOpacityEffect):
            return effect

        effect = QGraphicsOpacityEffect(widget)

        effect.setOpacity(1.0)

        widget.setGraphicsEffect(effect)

        return effect
    
        ###########################################################################
    # Fade
    ###########################################################################

    @staticmethod
    def fade(
        widget: QWidget,
        start: float,
        end: float,
        *,
        duration: int = DEFAULT,
        easing=EASING,
        finished: Optional[Callable] = None,
    ) -> QPropertyAnimation:
        """
        Animate widget opacity.
        """

        effect = Animations.opacity_effect(widget)

        animation = Animations.animate(
            effect,
            b"opacity",
            start,
            end,
            duration=duration,
            easing=easing,
            finished=finished,
        )

        Animations._store(widget, animation)

        return animation
    
        ###########################################################################
    # Fade In
    ###########################################################################

    @staticmethod
    def fade_in(
        widget: QWidget,
        *,
        duration: int = DEFAULT,
        finished: Optional[Callable] = None,
    ) -> QPropertyAnimation:
        """
        Fade widget in.
        """

        return Animations.fade(
            widget,
            0.0,
            1.0,
            duration=duration,
            finished=finished,
        )
    
        ###########################################################################
    # Fade Out
    ###########################################################################

    @staticmethod
    def fade_out(
        widget: QWidget,
        *,
        duration: int = DEFAULT,
        finished: Optional[Callable] = None,
    ) -> QPropertyAnimation:
        """
        Fade widget out.
        """

        return Animations.fade(
            widget,
            1.0,
            0.0,
            duration=duration,
            finished=finished,
        )
    
        ###########################################################################
    # Fade Toggle
    ###########################################################################

    @staticmethod
    def fade_toggle(
        widget: QWidget,
        *,
        duration: int = DEFAULT,
        finished: Optional[Callable] = None,
    ) -> QPropertyAnimation:
        """
        Toggle widget opacity.
        """

        effect = Animations.opacity_effect(widget)

        if effect.opacity() > 0.5:

            return Animations.fade_out(
                widget,
                duration=duration,
                finished=finished,
            )

        return Animations.fade_in(
            widget,
            duration=duration,
            finished=finished,
        )
        ###########################################################################
    # Set Opacity
    ###########################################################################

    @staticmethod
    def set_opacity(
        widget: QWidget,
        value: float,
    ) -> None:
        """
        Set widget opacity immediately.
        """

        effect = Animations.opacity_effect(widget)

        effect.setOpacity(
            max(
                0.0,
                min(
                    1.0,
                    value,
                )
            )
        )

    ###############################################################################
# Move
###############################################################################

    @staticmethod
    def move(
     widget: QWidget,
     end,
     *,
     duration: int = DEFAULT,
     easing=EASING,
     finished: Optional[Callable] = None,
 ) -> QPropertyAnimation:
     """
     Animate widget position.
     """

     return Animations.animate(
        widget,
        b"pos",
        widget.pos(),
        end,
        duration=duration,
        easing=easing,
        finished=finished,
    )

    ###############################################################################
# Move To
###############################################################################

    @staticmethod
    def move_to(
     widget: QWidget,
     x: int,
     y: int,
     *,
     duration: int = DEFAULT,
     easing=EASING,
     finished: Optional[Callable] = None,
):

     return Animations.move(
        widget,
        QPoint(x, y),
        duration=duration,
        easing=easing,
        finished=finished,
    )


    ###############################################################################
# Move By
###############################################################################

    @staticmethod
    def move_by(
     widget: QWidget,
     dx: int,
     dy: int,
     *,
     duration: int = DEFAULT,
     easing=EASING,
     finished: Optional[Callable] = None,
):

     end = widget.pos() + QPoint(dx, dy)

     return Animations.move(
        widget,
        end,
        duration=duration,
        easing=easing,
        finished=finished,
    )


    ###############################################################################
# Slide Left
###############################################################################

    @staticmethod
    def slide_left(
     widget: QWidget,
     distance: int = 40,
     *,
     duration: int = DEFAULT,
     easing=EASING,
):

     return Animations.move_by(
        widget,
        -distance,
        0,
        duration=duration,
        easing=easing,
    )


    ###############################################################################
# Slide Right
###############################################################################

    @staticmethod
    def slide_right(
     widget: QWidget,
     distance: int = 40,
     *,
     duration: int = DEFAULT,
     easing=EASING,
):

     return Animations.move_by(
        widget,
        distance,
        0,
        duration=duration,
        easing=easing,
    )

    ###############################################################################
# Slide Up
###############################################################################

    @staticmethod
    def slide_up(
    widget: QWidget,
    distance: int = 40,
    *,
    duration: int = DEFAULT,
    easing=EASING,
):

     return Animations.move_by(
        widget,
        0,
        -distance,
        duration=duration,
        easing=easing,
    )


    ###############################################################################
# Slide Down
###############################################################################

    @staticmethod
    def slide_down(
    widget: QWidget,
    distance: int = 40,
    *,
    duration: int = DEFAULT,
    easing=EASING,
):

     return Animations.move_by(
        widget,
        0,
        distance,
        duration=duration,
        easing=easing,
    )


    ###############################################################################
# Slide From Left
###############################################################################

    @staticmethod
    def slide_from_left(
    widget: QWidget,
    distance: int = 40,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
):

     end = widget.pos()

     start = end - QPoint(distance, 0)

     widget.move(start)

     return Animations.move(
        widget,
        end,
        duration=duration,
        easing=easing,
        finished=finished,
    )


    ###############################################################################
# Slide From Top
###############################################################################

    @staticmethod
    def slide_from_top(
    widget: QWidget,
    distance: int = 40,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
):

     end = widget.pos()

     start = end - QPoint(0, distance)

     widget.move(start)

     return Animations.move(
        widget,
        end,
        duration=duration,
        easing=easing,
        finished=finished,
    )

    ###########################################################################
    # Move
    ###########################################################################


    @staticmethod
    def move(
        widget: QWidget,
        end: QPoint,
        *,
        duration: int = DEFAULT,
        easing=EASING,
        finished: Optional[Callable] = None,
    ) -> QPropertyAnimation:
        """
        Animate the widget to a new position.
        """

        return Animations.animate(
            widget,
            b"pos",
            widget.pos(),
            end,
            duration=duration,
            easing=easing,
            finished=finished,
        )
    
    ###############################################################################
# Geometry
###############################################################################


    @staticmethod
    def geometry(
    widget: QWidget,
    end: QRect,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
 ) -> QPropertyAnimation:
     """
     Animate widget geometry.
     """

     return Animations.animate(
        widget,
        b"geometry",
        widget.geometry(),
        end,
        duration=duration,
        easing=easing,
        finished=finished,
    )


    ###############################################################################
# Resize
###############################################################################


    @staticmethod
    def resize(
    widget: QWidget,
    width: int,
    height: int,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
) -> QPropertyAnimation:
     """
     Animate widget size.
     """

     rect = QRect(
        widget.x(),
        widget.y(),
        width,
        height,
    )

     return Animations.geometry(
        widget,
        rect,
        duration=duration,
        easing=easing,
        finished=finished,
    )


    ###############################################################################
# Resize By
###############################################################################


    @staticmethod
    def resize_by(
    widget: QWidget,
    dw: int,
    dh: int,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
) -> QPropertyAnimation:
     """
     Increase or decrease widget size.
     """

     return Animations.resize(
        widget,
        widget.width() + dw,
        widget.height() + dh,
        duration=duration,
        easing=easing,
        finished=finished,
    )


    ###############################################################################
# Expand Width
###############################################################################


    @staticmethod
    def expand_width(
    widget: QWidget,
    width: int,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
) -> QPropertyAnimation:
     """
     Expand widget width.
     """

     return Animations.resize(
        widget,
        width,
        widget.height(),
        duration=duration,
        easing=easing,
        finished=finished,
    )


    ###############################################################################
# Expand Height
###############################################################################


    @staticmethod
    def expand_height(
    widget: QWidget,
    height: int,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
) -> QPropertyAnimation:
     """
    Expand widget height.
    """

     return Animations.resize(
        widget,
        widget.width(),
        height,
        duration=duration,
        easing=easing,
        finished=finished,
    )

    ###############################################################################
# Collapse Width
###############################################################################


    @staticmethod
    def collapse_width(
    widget: QWidget,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
) -> QPropertyAnimation:
     """
    Collapse widget width.
    """

     return Animations.expand_width(
        widget,
        0,
        duration=duration,
        easing=easing,
        finished=finished,
    )


    ###############################################################################
# Collapse Height
###############################################################################


    @staticmethod
    def collapse_height(
    widget: QWidget,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
) -> QPropertyAnimation:
     """
    Collapse widget height.
    """

     return Animations.expand_height(
        widget,
        0,
        duration=duration,
        easing=easing,
        finished=finished,
    )

    ###############################################################################
# Expand
###############################################################################


    @staticmethod
    def expand(
    widget: QWidget,
    width: int,
    height: int,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
) -> QPropertyAnimation:
     """
    Expand widget in both directions.
    """

     return Animations.resize(
        widget,
        width,
        height,
        duration=duration,
        easing=easing,
        finished=finished,
    )

    ###############################################################################
# Collapse
###############################################################################


    @staticmethod
    def collapse(
    widget: QWidget,
    *,
    duration: int = DEFAULT,
    easing=EASING,
    finished: Optional[Callable] = None,
) -> QPropertyAnimation:
     """
    Collapse widget completely.
    """

     return Animations.resize(
        widget,
        0,
        0,
        duration=duration,
        easing=easing,
        finished=finished,
    )

    ###############################################################################
# Pulse
###############################################################################


    @staticmethod
    def pulse(
    widget: QWidget,
    *,
    scale: int = 6,
    duration: int = FAST,
) -> QSequentialAnimationGroup:
     """
    Pulse the widget by expanding then restoring it.
    """

     rect = widget.geometry()

     expanded = rect.adjusted(
        -scale,
        -scale,
        scale,
        scale,
    )

     enlarge = QPropertyAnimation(
        widget,
        b"geometry",
        widget,
    )

     enlarge.setDuration(duration)

     enlarge.setStartValue(rect)

     enlarge.setEndValue(expanded)

     enlarge.setEasingCurve(
        QEasingCurve.OutQuad,
    )

     shrink = QPropertyAnimation(
        widget,
        b"geometry",
        widget,
    )

     shrink.setDuration(duration)

     shrink.setStartValue(expanded)

     shrink.setEndValue(rect)

     shrink.setEasingCurve(
        QEasingCurve.InQuad,
    )

     group = QSequentialAnimationGroup(widget)

     group.addAnimation(enlarge)

     group.addAnimation(shrink)

     group.start()

     Animations._store(
        widget,
        group,
    )

     return group
    
    ###############################################################################
# Shake
###############################################################################


    @staticmethod
    def shake(
    widget: QWidget,
    *,
    distance: int = 8,
    duration: int = 320,
) -> QPropertyAnimation:
     """
    Shake the widget horizontally.
    """

     animation = QPropertyAnimation(
        widget,
        b"pos",
        widget,
    )

     p = widget.pos()

     animation.setDuration(duration)

     animation.setKeyValueAt(
        0.0,
        p,
    )

     animation.setKeyValueAt(
        0.10,
        p + QPoint(-distance, 0),
    )

     animation.setKeyValueAt(
        0.20,
        p + QPoint(distance, 0),
    )

     animation.setKeyValueAt(
        0.35,
        p + QPoint(-distance, 0),
    )

     animation.setKeyValueAt(
        0.50,
        p + QPoint(distance, 0),
    )

     animation.setKeyValueAt(
        0.65,
        p + QPoint(-distance // 2, 0),
    )

     animation.setKeyValueAt(
        0.80,
        p + QPoint(distance // 2, 0),
    )

     animation.setKeyValueAt(
        1.0,
        p,
    )

     animation.start()

     Animations._store(
        widget,
        animation,
    )

     return animation
    ###############################################################################
# Flash
###############################################################################


    @staticmethod
    def flash(
    widget: QWidget,
    *,
    duration: int = DEFAULT,
):

     return Animations.fade(
        widget,
        1.0,
        0.2,
        duration=duration,
    )
    ###############################################################################
# Breathing Glow
###############################################################################


    @staticmethod
    def breathing_glow(
    widget: QWidget,
    *,
    minimum: int = 18,
    maximum: int = 42,
    duration: int = 900,
):

     effect = widget.graphicsEffect()

     if not isinstance(
        effect,
        QGraphicsDropShadowEffect,
    ):

        return None

     grow = QPropertyAnimation(
        effect,
        b"blurRadius",
        widget,
    )

     grow.setDuration(duration)
 
     grow.setStartValue(minimum)

     grow.setEndValue(maximum)

     grow.setEasingCurve(
        QEasingCurve.InOutSine,
    )

     shrink = QPropertyAnimation(
        effect,
        b"blurRadius",
        widget,
    )

     shrink.setDuration(duration)

     shrink.setStartValue(maximum)

     shrink.setEndValue(minimum)

     shrink.setEasingCurve(
        QEasingCurve.InOutSine,
    )

     group = QSequentialAnimationGroup(
        widget,
    )

     group.addAnimation(grow)

     group.addAnimation(shrink)

     group.setLoopCount(-1)

     group.start()

     Animations._store(
        widget,
        group,
    )

     return group
    
    ###############################################################################
# Hover
###############################################################################


    @staticmethod
    def hover(
         widget: QWidget,
):

     return Animations.pulse(
        widget,
        scale=3,
        duration=FAST,
    )
    ###############################################################################
# Parallel
###############################################################################


    @staticmethod
    def parallel(
    *animations,
    parent: Optional[QObject] = None,
    auto_start: bool = True,
) -> QParallelAnimationGroup:
     """
    Run multiple animations simultaneously.
    """

     group = QParallelAnimationGroup(parent)

     for animation in animations:

        if animation is not None:

            group.addAnimation(animation)

     if auto_start:

        group.start()

     return group
    
    ###############################################################################
# Sequential
###############################################################################


    @staticmethod
    def sequential(
    *animations,
    parent: Optional[QObject] = None,
    auto_start: bool = True,
) -> QSequentialAnimationGroup:
     """
    Run multiple animations one after another.
    """

     group = QSequentialAnimationGroup(parent)

     for animation in animations:

        if animation is not None:

            group.addAnimation(animation)

     if auto_start:

        group.start()

     return group
    
    ###############################################################################
# Delay
###############################################################################


    @staticmethod
    def delay(
    milliseconds: int,
) -> QPauseAnimation:
     """
    Create a pause animation.
    """

     return QPauseAnimation(milliseconds)
    

    ###############################################################################
# Then
###############################################################################


    @staticmethod
    def then(
    *animations,
    parent: Optional[QObject] = None,
) -> QSequentialAnimationGroup:
     """
    Alias for sequential().
    """

     return Animations.sequential(
        *animations,
        parent=parent,
    )


    ###############################################################################
# Together
###############################################################################


    @staticmethod
    def together(
    *animations,
    parent: Optional[QObject] = None,
) -> QParallelAnimationGroup:
     """
    Alias for parallel().
    """

     return Animations.parallel(
        *animations,
        parent=parent,
    )

    ###############################################################################
# Loop
###############################################################################


    @staticmethod
    def loop(
    animation,
    count: int = -1,
):
     """
    Loop an animation or animation group.
    """

     animation.setLoopCount(count)

     return animation
    
    ###############################################################################
# On Finished
###############################################################################


    @staticmethod
    def on_finished(
    animation,
    callback: Callable,
):
     """
    Connect a callback to the animation's finished signal.
    """

     animation.finished.connect(callback)

     return animation
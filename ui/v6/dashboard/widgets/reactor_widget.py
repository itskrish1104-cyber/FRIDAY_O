"""
===============================================================================

FRIDAY OS V6

Reactor Widget

Animated AI Core.

===============================================================================
"""

from __future__ import annotations

import math

from PySide6.QtCore import Qt

from PySide6.QtGui import (
    QColor,
    QPainter,
    QPen,
    QRadialGradient,
)

from PySide6.QtWidgets import QWidget

from ui.v6.dashboard.animations.animation_manager import AnimationManager
from ui.v6.dashboard.themes.dashboard_theme import DashboardTheme


class ReactorWidget(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        animation: AnimationManager,

        parent=None,

    ):

        super().__init__(parent)

        self.animation = animation

        self.animation.frame_changed.connect(

            self.update

        )

        self.setMinimumSize(

            DashboardTheme.REACTOR_SIZE,

            DashboardTheme.REACTOR_SIZE,

        )

        self.setAttribute(

            Qt.WA_TranslucentBackground

        )

                ###############################################################
        # Particles
        ###############################################################

        self.particles = []

        for i in range(32):

            self.particles.append(

                {

                    "angle": i * 11.25,

                    "radius": DashboardTheme.MIDDLE_RING,

                    "speed": 0.3 + (i % 5) * 0.12,

                    "size": 2 + (i % 3),

                }

            )

            ###############################################################
        # Voice
        ###############################################################

            self.voice_level = 0.0

    ###########################################################################
    # Paint
    ###########################################################################

    def paintEvent(self, event):

        painter.setRenderHint(

    QPainter.SmoothPixmapTransform

)

        painter = QPainter(self)

        painter.setRenderHint(

            QPainter.Antialiasing

        )

        cx = self.width() / 2

        cy = self.height() / 2

        self._draw_glow(

            painter,

            cx,

            cy,

        )

        self._draw_pulse(

            painter,

            cx,

            cy,

        )

        self._draw_particles(

            painter,

            cx,

            cy,

        )

        self._draw_core(

            painter,

            cx,

            cy,

        )

        self._draw_energy_ring(

            painter,

            cx,

            cy,

        )


        self._draw_inner_ring(

            painter,

            cx,

            cy,

        )

        self._draw_middle_ring(

            painter,

            cx,

            cy,

        )

        self._draw_outer_ring(

            painter,

            cx,

            cy,

        )

        self._draw_scanner(

            painter,

            cx,

            cy,

        )



    ###########################################################################
    # Core
    ###########################################################################

    def _draw_core(

        self,

        painter,

        cx,

        cy,

    ):

        radius = DashboardTheme.CORE_RADIUS

        pulse = max(
    self.animation.pulse_value(),
    self.voice_level,
)

        glow = radius + 18 + pulse * 24

        gradient = QRadialGradient(

            cx,

            cy,

            glow,

        )

        gradient.setColorAt(

            0.0,

            QColor(DashboardTheme.WHITE),

        )

        gradient.setColorAt(

            0.4,

            QColor(DashboardTheme.CYAN),

        )

        gradient.setColorAt(

            1.0,

            QColor(0, 0, 0, 0),

        )

        painter.setBrush(

            gradient

        )

        painter.setPen(

            Qt.NoPen

        )

        painter.drawEllipse(

            int(cx - glow),

            int(cy - glow),

            int(glow * 2),

            int(glow * 2),

        )

        painter.save()

        painter.translate(

    cx,

    cy,

)

        painter.rotate(

    self.animation.rotation_angle()

)

        pen = QPen(

    QColor(DashboardTheme.WHITE)

)

        pen.setWidth(2)

        painter.setPen(pen)

        painter.drawLine(

    -12,

    0,

    12,

    0,

)

        painter.drawLine(

    0,

    -12,

    0,

    12,

)

        painter.restore()

    ###########################################################################
    # Rings
    ###########################################################################

    def _draw_inner_ring(

        self,

        painter,

        cx,

        cy,

    ):

        self._draw_ring(

            painter,

            cx,

            cy,

            DashboardTheme.INNER_RING,

            self.animation.rotation_angle(),

            3,

        )

    ###########################################################################

    def _draw_middle_ring(

        self,

        painter,

        cx,

        cy,

    ):

        self._draw_ring(

            painter,

            cx,

            cy,

            DashboardTheme.MIDDLE_RING,

            -self.animation.rotation_angle() * 0.6,

            2,

        )

    ###########################################################################

    def _draw_outer_ring(

        self,

        painter,

        cx,

        cy,

    ):

        self._draw_ring(

            painter,

            cx,

            cy,

            DashboardTheme.OUTER_RING,

            self.animation.rotation_angle() * 0.25,

            1,

        )

    ###########################################################################
    # Ring
    ###########################################################################

    def _draw_ring(

        self,

        painter,

        cx,

        cy,

        radius,

        rotation,

        width,

    ):

        painter.save()

        painter.translate(

            cx,

            cy,

        )

        painter.rotate(

            rotation,

        )

        pen = QPen(

            QColor(DashboardTheme.CYAN)

        )

        pen.setWidth(width)

        painter.setPen(

            pen

        )

        painter.setBrush(

            Qt.NoBrush

        )
        glow = QColor(DashboardTheme.GLOW_CYAN)

        glow.setAlpha(70)

        glow_pen = QPen(glow)

        glow_pen.setWidth(width + 4)

        painter.setPen(glow_pen)

        painter.drawEllipse(

    -radius,

    -radius,

    radius * 2,

    radius * 2,

)

        painter.drawEllipse(

            -radius,

            -radius,

            radius * 2,

            radius * 2,

        )

        for angle in range(

            0,

            360,

            30,

        ):

            x1 = math.cos(

                math.radians(angle)

            ) * radius

            y1 = math.sin(

                math.radians(angle)

            ) * radius

            x2 = math.cos(

                math.radians(angle)

            ) * (radius + 10)

            y2 = math.sin(

                math.radians(angle)

            ) * (radius + 10)

            painter.drawLine(

                int(x1),

                int(y1),

                int(x2),

                int(y2),

            )

        painter.restore()

    ###########################################################################
    # Energy Ring
    ###########################################################################

    def _draw_energy_ring(

        self,

        painter,

        cx,

        cy,

    ):

        painter.save()

        painter.translate(

            cx,

            cy,

        )

        painter.rotate(

            self.animation.rotation_angle() * 1.8

        )

        pen = QPen(

            QColor(DashboardTheme.GLOW_CYAN)

        )

        pen.setWidth(4)

        painter.setPen(

            pen

        )

        radius = DashboardTheme.INNER_RING - 18

        for start in range(0, 360, 45):

            painter.drawArc(

                -radius,

                -radius,

                radius * 2,

                radius * 2,

                start * 16,

                24 * 16,

            )

        painter.restore()


    ###########################################################################
    # Scanner Sweep
    ###########################################################################

    def _draw_scanner(

        self,

        painter,

        cx,

        cy,

    ):

        painter.save()

        painter.translate(

            cx,

            cy,

        )

        painter.rotate(

            self.animation.scanner_angle()

        )

        color = QColor(DashboardTheme.CYAN)

        color.setAlpha(180)

        pen = QPen(color)

        pen.setWidth(2)

        painter.setPen(

            pen

        )

        radius = DashboardTheme.OUTER_RING

        painter.drawLine(

            0,

            0,

            radius,

            0,

        )

        painter.restore()

    ###########################################################################
    # Glow
    ###########################################################################

    def _draw_glow(

        self,

        painter,

        cx,

        cy,

    ):

        radius = DashboardTheme.OUTER_RING + 25

        gradient = QRadialGradient(

            cx,

            cy,

            radius,

        )

        gradient.setColorAt(

            0.0,

            QColor(0, 229, 255, 40),

        )

        gradient.setColorAt(

            0.5,

            QColor(0, 229, 255, 15),

        )

        gradient.setColorAt(

            1.0,

            QColor(0, 0, 0, 0),

        )

        painter.setBrush(

            gradient

        )

        painter.setPen(

            Qt.NoPen

        )

        painter.drawEllipse(

            int(cx - radius),

            int(cy - radius),

            radius * 2,

            radius * 2,

        )

    ###########################################################################
    # Orbit Particles
    ###########################################################################

    def _draw_particles(

        self,

        painter,

        cx,

        cy,

    ):

        painter.save()

        painter.setPen(Qt.NoPen)

        painter.setBrush(

            QColor(DashboardTheme.GLOW_CYAN)

        )

        for particle in self.particles:

            angle = math.radians(

                particle["angle"]

                +

                self.animation.elapsed_time()

                * particle["speed"]

                * 120

            )

            radius = particle["radius"]

            x = cx + math.cos(angle) * radius

            y = cy + math.sin(angle) * radius

            painter.drawEllipse(

                int(x - particle["size"]),

                int(y - particle["size"]),

                particle["size"] * 2,

                particle["size"] * 2,

            )

        painter.restore()


    ###########################################################################
    # Pulse Rings
    ###########################################################################

    def _draw_pulse(

        self,

        painter,

        cx,

        cy,

    ):

        painter.save()

        pulse = max(
    self.animation.pulse_value(),
    self.voice_level,
)

        radius = DashboardTheme.OUTER_RING + pulse * 18

        color = QColor(

            DashboardTheme.CYAN

        )

        color.setAlpha(

            int(

                120

                *

                (1.0 - pulse)

            )

        )

        pen = QPen(color)

        pen.setWidth(2)

        painter.setPen(pen)

        painter.setBrush(Qt.NoBrush)

        painter.drawEllipse(

            int(cx - radius),

            int(cy - radius),

            int(radius * 2),

            int(radius * 2),

        )

        painter.restore()


    ###########################################################################
    # Orbit Nodes
    ###########################################################################

    def _draw_nodes(

        self,

        painter,

        cx,

        cy,

    ):

        painter.save()

        painter.setPen(Qt.NoPen)

        painter.setBrush(

            QColor(DashboardTheme.WHITE)

        )

        radius = DashboardTheme.OUTER_RING

        rotation = self.animation.rotation_angle()

        for angle in range(

            0,

            360,

            60,

        ):

            theta = math.radians(

                angle

                +

                rotation

            )

            x = cx + math.cos(theta) * radius

            y = cy + math.sin(theta) * radius

            painter.drawEllipse(

                int(x - 4),

                int(y - 4),

                8,

                8,

            )

        painter.restore()

    ###########################################################################
    # Voice Level
    ###########################################################################

    def set_voice_level(
        self,
        level: float,
    ):

        self.voice_level = max(
            0.0,
            min(
                1.0,
                level,
            ),
        )
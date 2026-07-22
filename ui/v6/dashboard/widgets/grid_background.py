"""
===============================================================================

FRIDAY OS V6

Grid Background

Animated futuristic dashboard background.

===============================================================================
"""

from __future__ import annotations

import math

from PySide6.QtCore import Qt

from PySide6.QtGui import (
    QColor,
    QPainter,
    QPen,
)

from PySide6.QtWidgets import QWidget

from ui.v6.dashboard.themes.dashboard_theme import DashboardTheme
from ui.v6.dashboard.animations.animation_manager import AnimationManager


class GridBackground(QWidget):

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

        self.setAttribute(

            Qt.WA_TransparentForMouseEvents

        )

        self.setAutoFillBackground(False)

    ###########################################################################
    # Paint
    ###########################################################################

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(

            QPainter.Antialiasing

        )

        painter.fillRect(

            self.rect(),

            QColor(

                DashboardTheme.BACKGROUND

            )

        )

        self._draw_grid(painter)

        self._draw_crosshair(painter)

        self._draw_radar_rings(painter)

        self._draw_scan_line(painter)

    ###########################################################################
    # Grid
    ###########################################################################

    def _draw_grid(self, painter):

        spacing = DashboardTheme.GRID_SIZE

        pen = QPen(

            QColor(DashboardTheme.GRID)

        )

        pen.setWidth(1)

        painter.setPen(pen)

        w = self.width()

        h = self.height()

        for x in range(0, w, spacing):

            painter.drawLine(

                x,

                0,

                x,

                h,

            )

        for y in range(0, h, spacing):

            painter.drawLine(

                0,

                y,

                w,

                y,

            )

    ###########################################################################
    # Crosshair
    ###########################################################################

    def _draw_crosshair(self, painter):

        cx = self.width() // 2

        cy = self.height() // 2

        pen = QPen(

            QColor(DashboardTheme.BORDER_LIGHT)

        )

        pen.setWidth(2)

        painter.setPen(pen)

        painter.drawLine(

            cx,

            0,

            cx,

            self.height(),

        )

        painter.drawLine(

            0,

            cy,

            self.width(),

            cy,

        )

    ###########################################################################
    # Radar Rings
    ###########################################################################

    def _draw_radar_rings(self, painter):

        cx = self.width() // 2

        cy = self.height() // 2

        pen = QPen(

            QColor(DashboardTheme.BORDER)

        )

        pen.setWidth(1)

        painter.setPen(pen)

        radius = 120

        while radius < max(

            self.width(),

            self.height(),

        ):

            painter.drawEllipse(

                cx - radius,

                cy - radius,

                radius * 2,

                radius * 2,

            )

            radius += 120

    ###########################################################################
    # Scan Line
    ###########################################################################

    def _draw_scan_line(self, painter):

        cx = self.width() // 2

        cy = self.height() // 2

        angle = math.radians(

            self.animation.scanner_angle()

        )

        radius = max(

            self.width(),

            self.height(),

        )

        x = cx + radius * math.cos(angle)

        y = cy + radius * math.sin(angle)

        pen = QPen(

            QColor(DashboardTheme.CYAN)

        )

        pen.setWidth(2)

        painter.setPen(pen)

        painter.drawLine(

            cx,

            cy,

            int(x),

            int(y),

        )
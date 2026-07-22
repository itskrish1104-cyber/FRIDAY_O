"""
===============================================================================
FRIDAY OS V6

Status Chip
-------------------------------------------------------------------------------
Reusable HUD component used throughout FRIDAY OS.

Author : FRIDAY OS V6
===============================================================================
"""

from __future__ import annotations
import math

from enum import Enum, auto

from PySide6.QtCore import (
    Qt,
    QTimer,
    QEasingCurve,
    QSize,
    QRectF,
    QPointF,
)

from PySide6.QtGui import (
    QColor,
    QPainter,
    QPainterPath,
    QPen,
    QBrush,
    QLinearGradient,
)

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
)


# =============================================================================
# States
# =============================================================================

class ChipState(Enum):

    GOOD = auto()

    WARNING = auto()

    CRITICAL = auto()

    OFFLINE = auto()

    DISABLED = auto()


# =============================================================================
# Status Chip
# =============================================================================

class StatusChip(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(
        self,
        icon: str,
        title: str,
        value: str = "--",
        parent=None,
    ):

        super().__init__(parent)

        # --------------------------------------------------------------
        # Data
        # --------------------------------------------------------------

        self._icon = icon
        self._title = title.upper()
        self._value = value

        self.state = ChipState.GOOD

        # --------------------------------------------------------------
        # Theme
        # --------------------------------------------------------------

        self.base_color = QColor("#00F5FF")
        self.current_color = QColor(self.base_color)
        self.target_color = QColor(self.base_color)

        self.background_top = QColor(24, 34, 52)
        self.background_bottom = QColor(7, 12, 20)

        # --------------------------------------------------------------
        # Animation
        # --------------------------------------------------------------

        self.hovered = False

        self.glow = 0.35
        self.target_glow = 0.35

        self.float_offset = 0.0
        self.target_float = 0.0

        self.border_alpha = 180

        self.pulse = 0.0
        self.time = 0.0

        # --------------------------------------------------------------
        # Labels
        # --------------------------------------------------------------

        self.icon_label = QLabel(self._icon)

        self.title_label = QLabel(self._title)

        self.value_label = QLabel(self._value)

        self._build()

        # --------------------------------------------------------------
        # Animation Timer
        # --------------------------------------------------------------

        self.timer = QTimer(self)

        self.timer.timeout.connect(self._animate)

        self.timer.start(16)

        self.setMouseTracking(True)

    ###########################################################################
    # Build
    ###########################################################################

    def _build(self):

        self.setMinimumSize(95, 78)

        self.setMaximumWidth(95)

        layout = QVBoxLayout(self)

        layout.setContentsMargins(8, 6, 8, 6)

        layout.setSpacing(2)

        # --------------------------------------------------------------

        self.icon_label.setAlignment(Qt.AlignCenter)

        self.title_label.setAlignment(Qt.AlignCenter)

        self.value_label.setAlignment(Qt.AlignCenter)

        # --------------------------------------------------------------

        self.icon_label.setStyleSheet("""
            color:white;
            font-size:18px;
            background:transparent;
        """)

        self.title_label.setStyleSheet("""
            color:#8FA5B5;
            font-size:9px;
            font-weight:bold;
            letter-spacing:1px;
            background:transparent;
        """)

        self.value_label.setStyleSheet("""
            color:white;
            font-size:16px;
            font-weight:bold;
            background:transparent;
        """)

        # --------------------------------------------------------------

        layout.addWidget(self.icon_label)

        layout.addWidget(self.title_label)

        layout.addStretch()

        layout.addWidget(self.value_label)

    ###########################################################################
    # Size Hint
    ###########################################################################

    def sizeHint(self):

        return QSize(95, 78)

    ###########################################################################
    # Public API
    ###########################################################################

    def set_value(self, value):

        self._value = str(value)

        self.value_label.setText(self._value)

    def set_icon(self, icon):

        self._icon = icon

        self.icon_label.setText(icon)

    def set_title(self, title):

        self._title = title.upper()

        self.title_label.setText(self._title)

    ###########################################################################
    # State
    ###########################################################################

    def set_state(self, state: ChipState):

        self.state = state

        if state == ChipState.GOOD:

            self.target_color = QColor("#00F5FF")

        elif state == ChipState.WARNING:

            self.target_color = QColor("#FFC83D")

        elif state == ChipState.CRITICAL:

            self.target_color = QColor("#FF5252")

        elif state == ChipState.OFFLINE:

            self.target_color = QColor("#909090")

        elif state == ChipState.DISABLED:

            self.target_color = QColor("#505050")

    ###########################################################################
    # Hover
    ###########################################################################

    def enterEvent(self, event):

        self.hovered = True

        self.target_glow = 1.0

        self.target_float = -3.0

        super().enterEvent(event)

    def leaveEvent(self, event):

        self.hovered = False

        self.target_glow = 0.35

        self.target_float = 0.0

        super().leaveEvent(event)

    ###########################################################################
    # Animation
    ###########################################################################

    def _animate(self):

        """
        Animation engine.

        Rendering comes in Part 2.
        """

        pass

        ###########################################################################
    # Animation Helpers
    ###########################################################################

    @staticmethod
    def _lerp(current: float, target: float, speed: float) -> float:
        """
        Linear interpolation.
        """
        return current + (target - current) * speed

    @staticmethod
    def _lerp_color(current: QColor, target: QColor, speed: float) -> QColor:
        """
        Smooth color interpolation.
        """

        r = int(current.red() + (target.red() - current.red()) * speed)
        g = int(current.green() + (target.green() - current.green()) * speed)
        b = int(current.blue() + (target.blue() - current.blue()) * speed)
        a = int(current.alpha() + (target.alpha() - current.alpha()) * speed)

        return QColor(r, g, b, a)

    ###########################################################################
    # Animation
    ###########################################################################

    def _animate(self):

        # --------------------------------------------------------------
        # Time
        # --------------------------------------------------------------

        self.time += 0.016

        # --------------------------------------------------------------
        # Glow
        # --------------------------------------------------------------

        self.glow = self._lerp(
            self.glow,
            self.target_glow,
            0.10,
        )

        # --------------------------------------------------------------
        # Floating
        # --------------------------------------------------------------

        self.float_offset = self._lerp(
            self.float_offset,
            self.target_float,
            0.12,
        )

        # --------------------------------------------------------------
        # Color
        # --------------------------------------------------------------

        self.current_color = self._lerp_color(
            self.current_color,
            self.target_color,
            0.08,
        )

        # --------------------------------------------------------------
        # Pulse
        # --------------------------------------------------------------

        import math

        self.pulse = (
            math.sin(self.time * 2.2) + 1.0
        ) * 0.5

        # --------------------------------------------------------------
        # Border Alpha
        # --------------------------------------------------------------

        if self.state == ChipState.GOOD:

            self.border_alpha = int(
                170 + self.pulse * 45
            )

        elif self.state == ChipState.WARNING:

            self.border_alpha = int(
                190 + self.pulse * 55
            )

        elif self.state == ChipState.CRITICAL:

            self.border_alpha = int(
                200 + self.pulse * 55
            )

        elif self.state == ChipState.OFFLINE:

            self.border_alpha = 120

        else:

            self.border_alpha = 70

        # --------------------------------------------------------------
        # Icon Animation
        # --------------------------------------------------------------

        self.icon_label.move(
            self.icon_label.x(),
            int(
                2
                + self.float_offset
                + math.sin(self.time * 3.5) * 0.4
            ),
        )

        # --------------------------------------------------------------
        # Repaint
        # --------------------------------------------------------------

        self.update()

    ###########################################################################
# Drawing Helpers
###########################################################################

    def _draw_glow(self, painter: QPainter, rect: QRectF):

     painter.save()

     for i in range(8):

        alpha = int(
            self.border_alpha *
            self.glow *
            (1.0 - i / 8)
            * 0.28
        )

        pen = QPen(
            QColor(
                self.current_color.red(),
                self.current_color.green(),
                self.current_color.blue(),
                alpha,
            ),
            10 - i,
        )

        painter.setPen(pen)

        painter.setBrush(Qt.NoBrush)

        painter.drawRoundedRect(
            rect.adjusted(
                -i * 0.5,
                -i * 0.5,
                i * 0.5,
                i * 0.5,
            ),
            10,
            10,
        )

     painter.restore()


###########################################################################

    def _draw_background(self, painter: QPainter, rect: QRectF):

     gradient = QLinearGradient(
        rect.topLeft(),
        rect.bottomLeft(),
    )

     gradient.setColorAt(
        0.0,
        QColor(26, 40, 58, 235),
    )

     gradient.setColorAt(
        1.0,
        QColor(8, 14, 24, 235),
    )

     painter.setPen(Qt.NoPen)

     painter.setBrush(QBrush(gradient))

     painter.drawRoundedRect(
        rect,
        10,
        10,
    )


###########################################################################

    def _draw_border(self, painter: QPainter, rect: QRectF):

     pen = QPen(
        QColor(
            self.current_color.red(),
            self.current_color.green(),
            self.current_color.blue(),
            self.border_alpha,
        ),
        1.5,
    )

     painter.setPen(pen)

     painter.setBrush(Qt.NoBrush)

     painter.drawRoundedRect(
        rect,
        10,
        10,
    )


###########################################################################

    def _draw_inner_border(self, painter: QPainter, rect: QRectF):

     pen = QPen(
        QColor(
            255,
            255,
            255,
            18,
        ),
        1,
    )

     painter.setPen(pen)

     painter.drawRoundedRect(
        rect.adjusted(
            2,
            2,
            -2,
            -2,
        ),
        8,
        8,
    )
     
     ###########################################################################
# Paint
###########################################################################

    def paintEvent(self, event):

     painter = QPainter(self)

     painter.setRenderHint(
        QPainter.Antialiasing
    )

     painter.setRenderHint(
        QPainter.TextAntialiasing
    )

     painter.setRenderHint(
        QPainter.SmoothPixmapTransform
    )

     painter.translate(
        0,
        self.float_offset,
    )

     rect = QRectF(
        self.rect()
    ).adjusted(
        4,
        4,
        -4,
        -4,
    )

    ########################################

     self._draw_glow(
        painter,
        rect,
    )

    ########################################

     self._draw_background(
        painter,
        rect,
    )

    ########################################

     self._draw_border(
        painter,
        rect,
    )

    ########################################

     self._draw_inner_border(
        painter,
        rect,
    )
     ########################################

     self._draw_top_highlight(
    painter,
    rect,
)

########################################

     self._draw_scanline(
    painter,
    rect,
)

########################################

     self._draw_corners(
    painter,
    rect,
)

     super().paintEvent(event)
     
    ###########################################################################
# Top Highlight
###########################################################################

    def _draw_top_highlight(self, painter: QPainter, rect: QRectF):

     gradient = QLinearGradient(
        rect.topLeft(),
        QPointF(rect.left(), rect.top() + rect.height() * 0.35),
    )

     gradient.setColorAt(
        0.0,
        QColor(255, 255, 255, 45),
    )

     gradient.setColorAt(
        1.0,
        QColor(255, 255, 255, 0),
    )

     path = QPainterPath()

     path.addRoundedRect(
        rect.adjusted(1, 1, -1, -rect.height() * 0.55),
        8,
        8,
    )

     painter.fillPath(path, gradient)

    ########################################

    ###########################################################################
# HUD Corners
###########################################################################

    def _draw_corners(self, painter: QPainter, rect: QRectF):

     painter.save()

     pen = QPen(
        self.current_color,
        1.6,
    )

     painter.setPen(pen)

     l = 10

    # Top Left
     painter.drawLine(rect.left(), rect.top()+l,
                     rect.left(), rect.top())

     painter.drawLine(rect.left(), rect.top(),
                     rect.left()+l, rect.top())

    # Top Right
     painter.drawLine(rect.right()-l, rect.top(),
                     rect.right(), rect.top())

     painter.drawLine(rect.right(), rect.top(),
                     rect.right(), rect.top()+l)

    # Bottom Left
     painter.drawLine(rect.left(), rect.bottom()-l,
                     rect.left(), rect.bottom())

     painter.drawLine(rect.left(), rect.bottom(),
                     rect.left()+l, rect.bottom())

    # Bottom Right
     painter.drawLine(rect.right()-l, rect.bottom(),
                     rect.right(), rect.bottom())

     painter.drawLine(rect.right(), rect.bottom()-l,
                     rect.right(), rect.bottom())

     painter.restore()

    ###########################################################################
# Scan Line
###########################################################################

    def _draw_scanline(self, painter: QPainter, rect: QRectF):

     

     y = rect.top() + (
        (math.sin(self.time * 0.9) + 1) * 0.5
    ) * rect.height()

     gradient = QLinearGradient(
        QPointF(rect.left(), y),
        QPointF(rect.right(), y),
    )

     gradient.setColorAt(
        0,
        QColor(0, 245, 255, 0),
    )

     gradient.setColorAt(
        0.5,
        QColor(
            self.current_color.red(),
            self.current_color.green(),
            self.current_color.blue(),
            40,
        ),
    )

     gradient.setColorAt(
        1,
        QColor(0, 245, 255, 0),
    )

     painter.fillRect(
        QRectF(
            rect.left()+5,
            y,
            rect.width()-10,
            1.5,
        ),
        gradient,
    )

     
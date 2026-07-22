"""
===============================================================================

FRIDAY OS V6

Status Chip

Reusable status indicator used throughout FRIDAY.

Responsibilities
----------------
✔ Status Text
✔ Status Color
✔ Dot Indicator
✔ Theme Support
✔ Capsule Painting

===============================================================================
"""

from __future__ import annotations

from enum import Enum, auto

from PySide6.QtCore import (
    Qt,
    QSize,
)

from PySide6.QtGui import (
    QColor,
    QPainter,
    QBrush,
    QPen,
    QFontMetrics,
)

from PySide6.QtWidgets import QWidget

from ui.theme.theme import Theme


# =============================================================================
# Status Types
# =============================================================================

class Status(Enum):

    READY = auto()
    ONLINE = auto()
    ACTIVE = auto()
    WARNING = auto()
    ERROR = auto()
    OFFLINE = auto()
    IDLE = auto()
    BUSY = auto()
    CUSTOM = auto()


# =============================================================================
# Status Chip
# =============================================================================

class StatusChip(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setAttribute(Qt.WA_StyledBackground, False)

        self._status = Status.READY
        self._text = "READY"

        self._radius = 12
        self._padding = 10
        self._dot_size = 8

        self._show_dot = True

        self._background = Theme.PANEL_BG_LIGHT
        self._border = Theme.BORDER

        self._text_color = Theme.TEXT

        self._status_color = Theme.ACCENT

        

        self.set_status("READY")

    # =========================================================================
    # UI
    # =========================================================================

    

    # =========================================================================
    # Public API
    # =========================================================================

    def set_text(self, text: str):

        self._text = text

        self.updateGeometry()

        self.update()


    # -------------------------------------------------------------------------

    def text(self):

        return self._text


    # -------------------------------------------------------------------------

    def set_status(self, status):

        if isinstance(status, Status):

            self._status = status

            text = status.name

        else:

            text = str(status).upper()

            try:
                self._status = Status[text]

            except KeyError:
                self._status = Status.CUSTOM

        self._text = text

        self._update_colors()

        self.update()


    # -------------------------------------------------------------------------

    def status(self):

        return self._status


    # -------------------------------------------------------------------------

    def set_dot_visible(self, visible: bool):

        self._show_dot = visible

        self.update()


    # -------------------------------------------------------------------------

    def dot_visible(self):

        return self._show_dot


    # -------------------------------------------------------------------------

    def set_status_color(self, color: QColor):

        self._status_color = QColor(color)

        self.update()


    # -------------------------------------------------------------------------

    def status_color(self):

        return QColor(self._status_color)


    # =========================================================================
    # Internal
    # =========================================================================

    def _update_colors(self):

        state = self._status

        if state == Status.ONLINE:
            self._status_color = Theme.SUCCESS

        elif state == Status.READY:
            self._status_color = Theme.ACCENT

        elif state == Status.ACTIVE:
            self._status_color = Theme.ACCENT

        elif state == Status.WARNING:
            self._status_color = Theme.WARNING

        elif state == Status.ERROR:
            self._status_color = Theme.ERROR

        elif state == Status.OFFLINE:
            self._status_color = Theme.DISABLED

        elif state == Status.IDLE:
            self._status_color = QColor(170, 120, 255)

        elif state == Status.BUSY:
            self._status_color = QColor(255, 210, 70)

        else:
            self._status_color = Theme.ACCENT


            # =========================================================================
            # Paint
            # =========================================================================

    def paintEvent(self, event):

         painter = QPainter(self)

         painter.setRenderHint(QPainter.Antialiasing)

         rect = self.rect().adjusted(0, 0, -1, -1)

        # ---------------------------------------------------------
        # Background
        # ---------------------------------------------------------

         painter.setBrush(QBrush(self._background))

         pen = QPen(self._border)

         pen.setWidth(1)

         painter.setPen(pen)

         painter.drawRoundedRect(
            rect,
            self._radius,
            self._radius,
        )

        # ---------------------------------------------------------
        # Dot
        # ---------------------------------------------------------

         x = self._padding

         if self._show_dot:

            painter.setPen(Qt.NoPen)

            painter.setBrush(
                self._status_color
            )

            dot_y = (self.height() - self._dot_size) / 2

            painter.drawEllipse(
                x,
                dot_y,
                self._dot_size,
                self._dot_size,
            )

            x += self._dot_size + 8

        # ---------------------------------------------------------
        # Text
        # ---------------------------------------------------------

         painter.setPen(self._text_color)

         painter.setFont(
            Theme.SMALL_FONT
        )

         metrics = painter.fontMetrics()

         text_y = (
            self.height()
            + metrics.ascent()
            - metrics.descent()
        ) / 2

         painter.drawText(
            x,
            int(text_y),
            self._text,
        )

    # =========================================================================
    # Size
    # =========================================================================

    def sizeHint(self):

        metrics = QFontMetrics(
            Theme.SMALL_FONT
        )

        width = (
            metrics.horizontalAdvance(self._text)
            + self._padding * 2
            + self._dot_size
            + 12
        )

        height = max(
            28,
            metrics.height() + 10,
        )

        return QSize(
            width,
            height,
        )


    # -------------------------------------------------------------------------

    def minimumSizeHint(self):

        return self.sizeHint()


    # =========================================================================
    # Theme
    # =========================================================================

    def apply_theme(self):

        self._background = Theme.PANEL_BG_LIGHT

        self._border = Theme.BORDER

        self._text_color = Theme.TEXT

        self._background = Theme.PANEL_BG_LIGHT

        self._border = Theme.BORDER

        self._text_color = Theme.TEXT

        self._update_colors()

        self.update()

        self._update_colors()

        self.update()


    # =========================================================================
    # Convenience API
    # =========================================================================

    def ready(self):

        self.set_status(Status.READY)


    # -------------------------------------------------------------------------

    def online(self):

        self.set_status(Status.ONLINE)


    # -------------------------------------------------------------------------

    def active(self):

        self.set_status(Status.ACTIVE)


    # -------------------------------------------------------------------------

    def offline(self):

        self.set_status(Status.OFFLINE)


    # -------------------------------------------------------------------------

    def warning(self):

        self.set_status(Status.WARNING)


    # -------------------------------------------------------------------------

    def error(self):

        self.set_status(Status.ERROR)


    # -------------------------------------------------------------------------

    def idle(self):

        self.set_status(Status.IDLE)


    # -------------------------------------------------------------------------

    def busy(self):

        self.set_status(Status.BUSY)


    # =========================================================================
    # Compatibility
    # =========================================================================

    def set_state(self, state):
        """
        Compatibility with BasePanel and GlassPanel.
        """

        name = str(state).split(".")[-1]

        try:

            self.set_status(name)

        except Exception:

            pass


    # =========================================================================
    # Animation Placeholders
    # =========================================================================

    def pulse(self):
        """
        Reserved for future AnimationManager.
        """
        pass


    # -------------------------------------------------------------------------

    def flash(self):
        """
        Reserved for future AnimationManager.
        """
        pass


    # =========================================================================
    # Visibility
    # =========================================================================

    def show_dot(self):

        self.set_dot_visible(True)


    # -------------------------------------------------------------------------

    def hide_dot(self):

        self.set_dot_visible(False)


    # =========================================================================
    # Debug
    # =========================================================================

    def __repr__(self):

        return (
            f"<StatusChip "
            f"status='{self._text}'>"
        )
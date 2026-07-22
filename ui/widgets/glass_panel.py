"""
FRIDAY OS V6
Glass Panel Widget

Author : FRIDAY OS
Framework : PySide6

A reusable futuristic glassmorphism panel that provides:

• Rounded corners
• Glass background
• Neon border
• Hover glow
• Shadow
• Animated border
• Theme support
• Future animation hooks

Every major widget in FRIDAY should inherit from this class.
"""

from __future__ import annotations
from ui.theme.theme import Theme
from ui.theme.effects import Effects


from enum import Enum, auto

from PySide6.QtCore import (
    QEasingCurve,
    Property,
    QPropertyAnimation,
    Qt,
)

from PySide6.QtGui import (
    QColor,
    QPainter,
    QPen,
    QBrush,
    QLinearGradient,
)
from PySide6.QtGui import (
    QPainterPath,
)
from PySide6.QtWidgets import (
    QFrame,
)
from ui.theme.animations import Animations

# ==========================================================
# Panel States
# ==========================================================

class PanelState(Enum):
    NORMAL = auto()
    HOVER = auto()
    ACTIVE = auto()
    SUCCESS = auto()
    WARNING = auto()
    ERROR = auto()
    DISABLED = auto()


# ==========================================================
# Glass Panel
# ==========================================================

class GlassPanel(QFrame):
    """
    Reusable futuristic glass panel.

    Responsibilities
    ----------------
    ✔ Paint glass background
    ✔ Draw border
    ✔ Hover glow
    ✔ Shadow
    ✔ Animations

    NOT responsible for:

    ✘ Layout
    ✘ Titles
    ✘ Status Chips
    ✘ Business Logic
    """

    # ------------------------------------------------------

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("GlassPanel")

        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setMouseTracking(True)

        # ------------------------------------------
        # Appearance
        # ------------------------------------------

        self._radius = Theme.RADIUS
        self._border_width = 2


        self._background_color = Theme.PANEL_BG
        self._border_color = Theme.BORDER
        self._glow_color = Theme.GLOW
        self._shadow_color = Theme.SHADOW

        # ------------------------------------------
        # State
        # ------------------------------------------

        self._state = PanelState.NORMAL

        self._hover_enabled = True
        self._shadow_enabled = True
        self._glow_enabled = True
        self._panel_path = QPainterPath()
        
        

        # ------------------------------------------
        # Animation Values
        # ------------------------------------------

        self._border_opacity = 70
        self._glow_strength = 0

        # ------------------------------------------
        # Shadow
        # ------------------------------------------

        self.shadow = Effects.panel_shadow(self)

        self.shadow = Effects.panel_shadow(self)

        Effects.update_shadow(
    self,
    y=0,
    color=self._shadow_color,
)

        # ------------------------------------------
        # Border Animation
        # ------------------------------------------

        self.border_animation = QPropertyAnimation(
            self,
            b"borderOpacity"
        )

        self.border_animation.setDuration(220)

        self.border_animation.setEasingCurve(
            QEasingCurve.OutCubic
        )

        # ------------------------------------------
        # Glow Animation
        # ------------------------------------------

        self.glow_animation = QPropertyAnimation(
            self,
            b"glowStrength"
        )

        self.glow_animation.setDuration(220)

        self.glow_animation.setEasingCurve(
            QEasingCurve.OutCubic
        )

    # ======================================================
    # Public API
    # ======================================================

    def set_radius(self, radius: int):

        self._radius = max(0, radius)

        self.update()

    def radius(self):

        return self._radius

    # ------------------------------------------------------

    def set_border_width(self, width: int):

        self._border_width = max(1, width)

        self.update()

    def border_width(self):

        return self._border_width

    # ------------------------------------------------------

    def set_background_color(self, color: QColor):

        self._background_color = QColor(color)

        self.update()

    def background_color(self):

        return QColor(self._background_color)

    # ------------------------------------------------------

    def set_border_color(self, color: QColor):

        self._border_color = QColor(color)

        self.update()

    def border_color(self):

        return QColor(self._border_color)

    # ------------------------------------------------------

    def set_glow_color(self, color: QColor):

        self._glow_color = QColor(color)

        self.shadow.setColor(color)

        self.update()

    def glow_color(self):

        return QColor(self._glow_color)

    # ------------------------------------------------------

    def enable_shadow(self, enabled: bool):

        self._shadow_enabled = enabled

        self.shadow.setEnabled(enabled)

    # ------------------------------------------------------

    def enable_hover(self, enabled: bool):

        self._hover_enabled = enabled

    # ------------------------------------------------------

    def enable_glow(self, enabled: bool):

        self._glow_enabled = enabled

        self.update()

    # ------------------------------------------------------

    def set_state(self, state: PanelState):

        self._state = state

        STATE_COLORS = {
    PanelState.NORMAL: Theme.ACCENT,
    PanelState.ACTIVE: Theme.ACCENT,
    PanelState.SUCCESS: Theme.SUCCESS,
    PanelState.WARNING: Theme.WARNING,
    PanelState.ERROR: Theme.ERROR,
    PanelState.DISABLED: Theme.DISABLED,
}

        self.set_border_color(
    STATE_COLORS.get(
        state,
        Theme.ACCENT,
    )
)
        self.update()


    # ======================================================
    # Animated Properties
    # ======================================================

    def get_border_opacity(self):

        return self._border_opacity

    def set_border_opacity(self, value):

        self._border_opacity = value

        self.update()

    borderOpacity = Property(
        int,
        get_border_opacity,
        set_border_opacity,
    )

    # ------------------------------------------------------

    def get_glow_strength(self):

        return self._glow_strength

    def set_glow_strength(self, value):

        self._glow_strength = value

        self.update()

    glowStrength = Property(
        float,
        get_glow_strength,
        set_glow_strength,
    )


# ==========================================================
# Hover Events
# ==========================================================

    def enterEvent(self, event):
        """
        Mouse enters panel.
        """

        if self._hover_enabled:

            self._state = PanelState.HOVER

            self.border_animation.stop()
            self.glow_animation.stop()

            self.border_animation.setStartValue(self._border_opacity)
            self.border_animation.setEndValue(180)
            self.border_animation.start()

            self.glow_animation.setStartValue(self._glow_strength)
            self.glow_animation.setEndValue(1.0)
            self.glow_animation.start()

        super().enterEvent(event)

    # ------------------------------------------------------

    def leaveEvent(self, event):
        """
        Mouse leaves panel.
        """

        if self._hover_enabled:

            self._state = PanelState.NORMAL

            self.border_animation.stop()
            self.glow_animation.stop()

            self.border_animation.setStartValue(self._border_opacity)
            self.border_animation.setEndValue(70)
            self.border_animation.start()

            self.glow_animation.setStartValue(self._glow_strength)
            self.glow_animation.setEndValue(0.0)
            self.glow_animation.start()

        super().leaveEvent(event)

# ==========================================================
# Paint Engine
# ==========================================================

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)

        rect = self.rect().adjusted(1, 1, -1, -1)

        self._paint_glow(painter, rect)

        self._paint_background(painter, rect)

        self._paint_glass_overlay(painter, rect)

        self._paint_border(painter, rect)

# ==========================================================
# Internal Paint Methods
# ==========================================================

    def _paint_background(self, painter, rect):

        painter.save()

        painter.setPen(Qt.NoPen)

        gradient = QLinearGradient(rect.topLeft(), rect.bottomLeft())

        gradient.setColorAt(0.0, Theme.PANEL_BG_LIGHT)
        gradient.setColorAt(1.0, Theme.PANEL_BG)

        painter.setBrush(QBrush(gradient))

        painter.drawRoundedRect(
            rect,
            self._radius,
            self._radius,
        )

        painter.restore()

    # ------------------------------------------------------

    def _paint_glass_overlay(self, painter, rect):

     painter.save()

     glass_rect = rect.adjusted(
        2,
        2,
        -2,
        -rect.height() // 2,
    )

     overlay = QLinearGradient(
        glass_rect.topLeft(),
        glass_rect.bottomLeft()
    )

     overlay.setColorAt(0.0, QColor(255, 255, 255, 40))
     overlay.setColorAt(0.5, QColor(255, 255, 255, 15))
     overlay.setColorAt(1.0, QColor(255, 255, 255, 0))

     painter.setPen(Qt.NoPen)
     painter.setBrush(QBrush(overlay))

     painter.drawRoundedRect(
        glass_rect,
        self._radius,
        self._radius,
    )

     painter.restore()

    # ------------------------------------------------------

    def _paint_border(self, painter, rect):

        painter.save()

        color = QColor(self._border_color)

        color.setAlpha(self._border_opacity)

        pen = QPen(color)

        pen.setWidth(self._border_width)

        painter.setPen(pen)

        painter.setBrush(Qt.NoBrush)

        painter.drawRoundedRect(
            rect,
            self._radius,
            self._radius,
        )

        painter.restore()

    # ------------------------------------------------------

    def _paint_glow(self, painter, rect):

        if not self._glow_enabled:
            return

        if self._glow_strength <= 0:
            return

        painter.save()

        for i in range(6):

            alpha = int(
                self._glow_strength *
                (22 - i * 3)
            )

            if alpha <= 0:
                continue

            glow = QColor(self._glow_color)

            glow.setAlpha(alpha)

            pen = QPen(glow)

            pen.setWidth(
                self._border_width + i * 2
            )

            painter.setPen(pen)

            painter.setBrush(Qt.NoBrush)

            painter.drawRoundedRect(
                rect.adjusted(
                    -i,
                    -i,
                    i,
                    i,
                ),
                self._radius + i,
                self._radius + i,
            )

        painter.restore()

# ==========================================================
# Utility
# ==========================================================

    def sizeHint(self):

        return self.minimumSizeHint()

    # ------------------------------------------------------

    def minimumSizeHint(self):

        return super().minimumSizeHint()
    

    # ==========================================================
# Convenience State Methods
# ==========================================================

    def normal(self):
        """Switch panel to normal state."""
        self.set_state(PanelState.NORMAL)

    # ------------------------------------------------------

    def active(self):
        """Switch panel to active state."""
        self.set_state(PanelState.ACTIVE)

    # ------------------------------------------------------

    def success(self):
        """Switch panel to success state."""
        self.set_state(PanelState.SUCCESS)
        self.flash()

    # ------------------------------------------------------

    def warning(self):
        """Switch panel to warning state."""
        self.set_state(PanelState.WARNING)
        self.flash()

    # ------------------------------------------------------

    def error(self):
        """Switch panel to error state."""
        self.set_state(PanelState.ERROR)
        self.flash()


# ==========================================================
# Animation API
# ==========================================================

    def pulse(self):
        """
        Pulse the border/glow once.
        Safe to call repeatedly.
        """

        if not self._glow_enabled:
            return

        self.border_animation.stop()
        self.glow_animation.stop()

        self.border_animation.setStartValue(self._border_opacity)
        self.border_animation.setEndValue(220)
        self.border_animation.start()

        self.glow_animation.setStartValue(0.0)
        self.glow_animation.setEndValue(1.0)
        self.glow_animation.start()

    # ------------------------------------------------------

    def flash(self):
        """
        Strong visual highlight.
        Useful for notifications or alerts.
        """

        if not self._glow_enabled:
            return

        self.border_animation.stop()
        self.glow_animation.stop()

        self.border_animation.setStartValue(255)
        self.border_animation.setEndValue(120)
        self.border_animation.start()

        self.glow_animation.setStartValue(1.0)
        self.glow_animation.setEndValue(0.2)
        self.glow_animation.start()

    # ------------------------------------------------------



# ==========================================================
# Property Getters
# ==========================================================

    @property
    def state(self):
        return self._state

    @property
    def hover_enabled(self):
        return self._hover_enabled

    @property
    def glow_enabled(self):
        return self._glow_enabled

    @property
    def shadow_enabled(self):
        return self._shadow_enabled


# ==========================================================
# Reset Helpers
# ==========================================================

    def reset_visuals(self):
        """
        Restore the default appearance.
        """

        self._border_opacity = 70
        self._glow_strength = 0.0
        self.set_state(PanelState.NORMAL)

        self.update()

    # ------------------------------------------------------

    def refresh(self):
        """
        Force repaint.
        """

        self.update()


# ==========================================================
# Destructor
# ==========================================================





    def resizeEvent(self, event):
       self._panel_path = QPainterPath()
       self._panel_path.addRoundedRect(
        self.rect().adjusted(1, 1, -1, -1),
        self._radius,
        self._radius,
    )

       super().resizeEvent(event)
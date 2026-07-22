"""
===============================================================================
FRIDAY OS V6
-------------------------------------------------------------------------------
Command Bar V3
-------------------------------------------------------------------------------
Cinematic HUD command bar for FRIDAY OS.

Author : FRIDAY OS
===============================================================================
"""

from __future__ import annotations

from datetime import datetime

from PySide6.QtCore import (
    Qt,
    QTimer,
    QRectF,
)

from PySide6.QtGui import (
    QColor,
    QPainter,
    QLinearGradient,
    QBrush,
    QPen,
    QFont,
)

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
    QSizePolicy,
)

from ui.widgets.command_bar.status_chip import (
    StatusChip,
    ChipState,
)


# =============================================================================
# Colors
# =============================================================================

HUD_BG_TOP = QColor(22, 30, 46, 235)
HUD_BG_BOTTOM = QColor(7, 11, 20, 235)

HUD_BORDER = QColor(0, 245, 255, 65)
HUD_GLOW = QColor(0, 245, 255, 140)

TEXT_PRIMARY = QColor(240, 248, 255)
TEXT_SECONDARY = QColor(150, 168, 182)

AI_READY = QColor(0, 245, 255)
AI_LISTENING = QColor(0, 255, 180)
AI_THINKING = QColor(255, 195, 0)
AI_SPEAKING = QColor(185, 120, 255)


# =============================================================================
# Command Bar
# =============================================================================

class CommandBar(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, hub=None, parent=None):

        super().__init__(parent)

        self.hub = hub

        # ------------------------------------------------------------------
        # Animation
        # ------------------------------------------------------------------

        self.scan_position = 0.0
        self.scan_speed = 2.0

        self.ai_pulse = 0.0
        self.ai_phase = 0.0

        self.ai_state = "READY"

        self._create_widgets()

        self._build_layout()

        self._connect_signals()

        print(hasattr(self, "_update_clock"))
        print(CommandBar.__dict__.keys())

        self._start_timers()

        self._update_clock()

        self.refresh()

    ###########################################################################
    # Widgets
    ###########################################################################

    def _create_widgets(self):

        # ----------------------------------------------------------
        # Logo
        # ----------------------------------------------------------

        self.logo_icon = QLabel("⚡")

        self.logo_icon.setAlignment(Qt.AlignCenter)

        self.logo_icon.setFont(
            QFont("Segoe UI Emoji", 20)
        )

        self.logo_title = QLabel("FRIDAY")

        self.logo_title.setFont(
            QFont("Segoe UI", 16, QFont.Bold)
        )

        self.logo_subtitle = QLabel("OS V6")

        self.logo_subtitle.setFont(
            QFont("Segoe UI", 9)
        )

        # ----------------------------------------------------------
        # AI State
        # ----------------------------------------------------------

        self.ai_indicator = QLabel("●")

        self.ai_indicator.setFont(
            QFont("Segoe UI", 14)
        )

        self.ai_status = QLabel("READY")

        self.ai_status.setFont(
            QFont("Segoe UI", 11, QFont.Bold)
        )

        # ----------------------------------------------------------
        # Status Chips
        # ----------------------------------------------------------

        self.cpu_chip = StatusChip(
            "⚡",
            "CPU"
        )

        self.ram_chip = StatusChip(
            "🧠",
            "RAM"
        )

        self.battery_chip = StatusChip(
            "🔋",
            "BAT"
        )

        self.network_chip = StatusChip(
            "🌐",
            "NET"
        )

        # ----------------------------------------------------------
        # Clock
        # ----------------------------------------------------------

        self.time_label = QLabel()

        self.time_label.setFont(
            QFont("Consolas", 18, QFont.Bold)
        )

        self.time_label.setAlignment(
            Qt.AlignRight
        )

        self.date_label = QLabel()

        self.date_label.setFont(
            QFont("Segoe UI", 9)
        )

        self.date_label.setAlignment(
            Qt.AlignRight
        )

        # ----------------------------------------------------------
        # Styling
        # ----------------------------------------------------------

        self.logo_title.setStyleSheet(
            "color:white;background:transparent;"
        )

        self.logo_subtitle.setStyleSheet(
            "color:#8EA6B6;background:transparent;"
        )

        self.logo_icon.setStyleSheet(
            "background:transparent;"
        )

        self.ai_status.setStyleSheet(
            "color:white;background:transparent;"
        )

        self.ai_indicator.setStyleSheet(
            "color:#00F5FF;background:transparent;"
        )

        self.time_label.setStyleSheet(
            "color:white;background:transparent;"
        )

        self.date_label.setStyleSheet(
            "color:#8EA6B6;background:transparent;"
        )

        ###########################################################################
    # Layout
    ###########################################################################

    def _build_layout(self):

        root = QHBoxLayout(self)

        root.setContentsMargins(
            20,
            8,
            20,
            8,
        )

        root.setSpacing(18)

        ###################################################################
        # Logo
        ###################################################################

        logo_layout = QVBoxLayout()

        logo_layout.setContentsMargins(0, 0, 0, 0)

        logo_layout.setSpacing(0)

        logo_layout.addWidget(
            self.logo_title
        )

        logo_layout.addWidget(
            self.logo_subtitle
        )

        logo_container = QHBoxLayout()

        logo_container.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        logo_container.setSpacing(8)

        logo_container.addWidget(
            self.logo_icon
        )

        logo_container.addLayout(
            logo_layout
        )

        root.addLayout(
            logo_container
        )

        ###################################################################
        # Space
        ###################################################################

        root.addSpacing(25)

        ###################################################################
        # AI Status
        ###################################################################

        ai_layout = QHBoxLayout()

        ai_layout.setSpacing(8)

        ai_layout.addWidget(
            self.ai_indicator
        )

        ai_layout.addWidget(
            self.ai_status
        )

        ai_layout.addStretch()

        root.addLayout(
            ai_layout,
            1,
        )

        ###################################################################
        # Status Chips
        ###################################################################

        chips_layout = QHBoxLayout()

        chips_layout.setSpacing(12)

        chips_layout.addWidget(
            self.cpu_chip
        )

        chips_layout.addWidget(
            self.ram_chip
        )

        chips_layout.addWidget(
            self.battery_chip
        )

        chips_layout.addWidget(
            self.network_chip
        )

        root.addLayout(
            chips_layout
        )

        ###################################################################
        # Space
        ###################################################################

        root.addSpacing(20)

        ###################################################################
        # Clock
        ###################################################################

        clock_layout = QVBoxLayout()

        clock_layout.setSpacing(0)

        clock_layout.addWidget(
            self.time_label
        )

        clock_layout.addWidget(
            self.date_label
        )

        root.addLayout(
            clock_layout
        )

        ###################################################################

        self.setLayout(root)

        self.setMinimumHeight(96)

        self.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed,
        )

    ###########################################################################
    # Signals
    ###########################################################################

    def _connect_signals(self):

        if self.hub is None:
            return

        self.hub.data_changed.connect(
            self._hub_changed
        )

    ###########################################################################
    # Timers
    ###########################################################################

    def _start_timers(self):

        ###############################################################
        # Clock
        ###############################################################

        self.clock_timer = QTimer(self)

        self.clock_timer.timeout.connect(
            self._update_clock
        )

        self.clock_timer.start(1000)

        ###############################################################
        # HUD Animation
        ###############################################################

        self.animation_timer = QTimer(self)

        self.animation_timer.timeout.connect(
            self._animate
        )

        self.animation_timer.start(16)

        ###########################################################################
    # Animation
    ###########################################################################

    def _animate(self):

        self.scan_position += self.scan_speed

        if self.scan_position > self.width() + 250:
            self.scan_position = -250

        self.ai_phase += 0.10

        import math

        self.ai_pulse = (
            math.sin(self.ai_phase) + 1.0
        ) * 0.5

        alpha = int(
            120 + self.ai_pulse * 135
        )

        color = self.ai_indicator.palette().windowText().color()

        self.ai_indicator.setStyleSheet(
            f"""
            QLabel
            {{
                color: rgba(
                    {color.red()},
                    {color.green()},
                    {color.blue()},
                    {alpha}
                );
                background: transparent;
            }}
            """
        )

        self.update()

    ###########################################################################
    # Clock
    ###########################################################################

    def _update_clock(self):

        now = datetime.now()

        self.time_label.setText(
            now.strftime("%H:%M")
        )

        self.date_label.setText(
            now.strftime("%a %d %b").upper()
        )

    ###########################################################################
    # DataHub
    ###########################################################################

    def _hub_changed(self, key):

        if key.startswith((
            "system.",
            "battery.",
            "network.",
        )):
            self.refresh()

    ###########################################################################
    # Helpers
    ###########################################################################

    @staticmethod
    def _safe_float(value):

        try:
            return float(value)
        except (TypeError, ValueError):
            return 0.0

    ###########################################################################
    # Refresh
    ###########################################################################

    def refresh(self):

        if self.hub is None:
            return

        ###############################################################
        # Read values
        ###############################################################

        cpu = self.hub.get(
            "system.cpu",
            0,
        )

        ram = self.hub.get(
            "system.memory",
            0,
        )

        battery = self.hub.get(
            "battery.percent",
            0,
        )

        connected = self.hub.get(
            "network.connected",
            False,
        )

        ###############################################################
        # Convert
        ###############################################################

        cpu_value = self._safe_float(cpu)

        ram_value = self._safe_float(ram)

        battery_value = self._safe_float(battery)

        ###############################################################
        # Values
        ###############################################################

        self.cpu_chip.set_value(
            f"{int(cpu_value)}%"
        )

        self.ram_chip.set_value(
            f"{int(ram_value)}%"
        )

        self.battery_chip.set_value(
            f"{int(battery_value)}%"
        )

        self.network_chip.set_value(
            "ONLINE" if connected else "OFFLINE"
        )

        ###############################################################
        # CPU State
        ###############################################################

        if cpu_value >= 90:

            self.cpu_chip.set_state(
                ChipState.CRITICAL
            )

        elif cpu_value >= 70:

            self.cpu_chip.set_state(
                ChipState.WARNING
            )

        else:

            self.cpu_chip.set_state(
                ChipState.GOOD
            )

        ###############################################################
        # RAM State
        ###############################################################

        if ram_value >= 90:

            self.ram_chip.set_state(
                ChipState.CRITICAL
            )

        elif ram_value >= 70:

            self.ram_chip.set_state(
                ChipState.WARNING
            )

        else:

            self.ram_chip.set_state(
                ChipState.GOOD
            )

        ###############################################################
        # Battery State
        ###############################################################

        if battery_value <= 20:

            self.battery_chip.set_state(
                ChipState.CRITICAL
            )

        elif battery_value <= 40:

            self.battery_chip.set_state(
                ChipState.WARNING
            )

        else:

            self.battery_chip.set_state(
                ChipState.GOOD
            )

        ###############################################################
        # Network State
        ###############################################################

        self.network_chip.set_state(

            ChipState.GOOD

            if connected

            else ChipState.OFFLINE

        )

    ###########################################################################
    # AI Status
    ###########################################################################

    def set_ai_state(self, state: str):

        state = state.upper()

        self.ai_state = state

        self.ai_status.setText(state)

        if state == "READY":

            color = AI_READY

        elif state == "LISTENING":

            color = AI_LISTENING

        elif state == "THINKING":

            color = AI_THINKING

        elif state == "SPEAKING":

            color = AI_SPEAKING

        else:

            color = TEXT_PRIMARY

        self.ai_indicator.setStyleSheet(
            f"""
            QLabel
            {{
                color: rgb(
                    {color.red()},
                    {color.green()},
                    {color.blue()}
                );
                background: transparent;
            }}
            """
        )

    ###########################################################################
    # Voice API
    ###########################################################################

    def set_voice_state(self, state: str):

        self.set_ai_state(state)


        ###########################################################################
    # Draw : Background
    ###########################################################################

    def _draw_background(
        self,
        painter: QPainter,
        rect: QRectF,
    ):

        gradient = QLinearGradient(
            rect.topLeft(),
            rect.bottomLeft(),
        )

        gradient.setColorAt(
            0.0,
            HUD_BG_TOP,
        )

        gradient.setColorAt(
            1.0,
            HUD_BG_BOTTOM,
        )

        painter.setPen(Qt.NoPen)

        painter.setBrush(
            QBrush(gradient)
        )

        painter.drawRoundedRect(
            rect,
            14,
            14,
        )

    ###########################################################################
    # Draw : Top Reflection
    ###########################################################################

    def _draw_reflection(
        self,
        painter: QPainter,
        rect: QRectF,
    ):

        reflection = QLinearGradient(
            rect.topLeft(),
            rect.bottomLeft(),
        )

        reflection.setColorAt(
            0.0,
            QColor(255, 255, 255, 45),
        )

        reflection.setColorAt(
            0.35,
            QColor(255, 255, 255, 10),
        )

        reflection.setColorAt(
            1.0,
            QColor(255, 255, 255, 0),
        )

        painter.setBrush(
            reflection
        )

        painter.setPen(
            Qt.NoPen
        )

        painter.drawRoundedRect(

            QRectF(

                rect.left() + 1,

                rect.top() + 1,

                rect.width() - 2,

                rect.height() * 0.45,

            ),

            12,

            12,

        )

    ###########################################################################
    # Draw : Border
    ###########################################################################

    def _draw_border(
        self,
        painter: QPainter,
        rect: QRectF,
    ):

        painter.setBrush(
            Qt.NoBrush
        )

        pen = QPen(
            HUD_BORDER,
            1.2,
        )

        painter.setPen(
            pen
        )

        painter.drawRoundedRect(
            rect,
            14,
            14,
        )

        ###############################################################

        inner = QPen(
            QColor(
                255,
                255,
                255,
                16,
            ),
            1,
        )

        painter.setPen(
            inner
        )

        painter.drawRoundedRect(

            rect.adjusted(

                2,

                2,

                -2,

                -2,

            ),

            11,

            11,

        )

    ###########################################################################
    # Draw : Top Accent
    ###########################################################################

    def _draw_top_accent(
        self,
        painter: QPainter,
        rect: QRectF,
    ):

        gradient = QLinearGradient(

            rect.left(),

            0,

            rect.right(),

            0,

        )

        gradient.setColorAt(
            0.0,
            QColor(0, 245, 255, 0),
        )

        gradient.setColorAt(
            0.5,
            QColor(0, 245, 255, 170),
        )

        gradient.setColorAt(
            1.0,
            QColor(0, 245, 255, 0),
        )

        painter.fillRect(

            QRectF(

                rect.left() + 28,

                rect.top() + 1,

                rect.width() - 56,

                2,

            ),

            gradient,

        )

    ###########################################################################
    # Draw : Scan Line
    ###########################################################################

    def _draw_scanline(
        self,
        painter: QPainter,
        rect: QRectF,
    ):

        width = 180

        x = self.scan_position

        gradient = QLinearGradient(

            x,

            0,

            x + width,

            0,

        )

        gradient.setColorAt(
            0.0,
            QColor(0, 245, 255, 0),
        )

        gradient.setColorAt(
            0.5,
            QColor(0, 245, 255, 32),
        )

        gradient.setColorAt(
            1.0,
            QColor(0, 245, 255, 0),
        )

        painter.fillRect(

            QRectF(

                rect.left(),

                rect.top(),

                rect.width(),

                rect.height(),

            ),

            gradient,

        )

    ###########################################################################
    # Paint Event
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

        rect = QRectF(

            self.rect()

        ).adjusted(

            2,

            2,

            -2,

            -2,

        )

        ###############################################################

        self._draw_background(
            painter,
            rect,
        )

        self._draw_reflection(
            painter,
            rect,
        )

        self._draw_scanline(
            painter,
            rect,
        )

        self._draw_top_accent(
            painter,
            rect,
        )

        self._draw_border(
            painter,
            rect,
        )

        ###############################################################

        super().paintEvent(event)


        ###########################################################################
    # Public API
    ###########################################################################

    def set_cpu(self, value: float):

        self.cpu_chip.set_value(f"{int(value)}%")

    def set_ram(self, value: float):

        self.ram_chip.set_value(f"{int(value)}%")

    def set_battery(self, value: float):

        self.battery_chip.set_value(f"{int(value)}%")

    def set_network(self, connected: bool):

        self.network_chip.set_value(
            "ONLINE" if connected else "OFFLINE"
        )

        self.network_chip.set_state(

            ChipState.GOOD

            if connected

            else ChipState.OFFLINE

        )

    ###########################################################################
    # Theme
    ###########################################################################

    def set_hud_color(
        self,
        color: QColor,
    ):

        global HUD_BORDER
        global HUD_GLOW

        HUD_BORDER = QColor(color)
        HUD_GLOW = QColor(color)

        self.update()

    ###########################################################################
    # Resize
    ###########################################################################

    def resizeEvent(self, event):

        super().resizeEvent(event)

        self.update()

    ###########################################################################
    # Show
    ###########################################################################

    def showEvent(self, event):

        super().showEvent(event)

        self.update()

    ###########################################################################
    # Hide
    ###########################################################################

    def hideEvent(self, event):

        super().hideEvent(event)

    ###########################################################################
    # Close
    ###########################################################################

    def closeEvent(self, event):

        if hasattr(self, "clock_timer"):

            self.clock_timer.stop()

        if hasattr(self, "animation_timer"):

            self.animation_timer.stop()

        super().closeEvent(event)

    ###########################################################################
    # Size Hint
    ###########################################################################

    def sizeHint(self):

        return self.minimumSizeHint()

    def minimumSizeHint(self):

        from PySide6.QtCore import QSize

        return QSize(
            900,
            98,
        )
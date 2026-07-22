"""
===============================================================================

FRIDAY OS V6

System Health Panel

Left dashboard module.

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto

from PySide6.QtCore import (
    Qt,
    QRectF,
    QPropertyAnimation,
    QEasingCurve,
)

from PySide6.QtGui import (
    QColor,
    QPainter,
    QLinearGradient,
    QPen,
    QBrush,
    QFont,
)

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QSizePolicy,
    QFrame,
)

from ui.widgets.base_widget import BaseWidget


###############################################################################
# HUD COLORS
###############################################################################

HUD_BG_TOP = QColor(20, 28, 40, 245)
HUD_BG_BOTTOM = QColor(10, 14, 22, 245)

HUD_BORDER = QColor(0, 245, 255, 70)

HUD_TEXT = QColor(235, 244, 255)

HUD_SECONDARY = QColor(130, 155, 170)

GOOD = QColor(0, 255, 170)

WARNING = QColor(255, 190, 0)

CRITICAL = QColor(255, 80, 80)

ACCENT = QColor(0, 245, 255)


###############################################################################
# HEALTH
###############################################################################

class HealthState(Enum):

    GOOD = auto()

    WARNING = auto()

    CRITICAL = auto()

    OFFLINE = auto()


###############################################################################
# DATA MODEL
###############################################################################

@dataclass
class Metric:

    icon: str

    title: str

    value: str = "--"

    subtitle: str = ""

    footer: str = ""

    state: HealthState = HealthState.GOOD


###############################################################################
# METRIC CARD
###############################################################################

class MetricCard(QFrame):
    BORDER_RADIUS = 16

    def __init__(
        self,
        metric: Metric,
        parent=None,
    ):

        super().__init__(parent)

        self.metric_data = metric

        self.setObjectName("MetricCard")

        self.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Fixed,

        )

        self.setMinimumHeight(110)

        ############################################################

        self.icon = QLabel(metric.icon)

        self.title = QLabel(metric.title)

        self.value = AnimatedValue(metric.value)

        self.subtitle = QLabel(metric.subtitle)

        self.badge = QLabel("NORMAL")

        self.badge.setAlignment(Qt.AlignCenter)

        self.badge.setFixedWidth(90)

        self.badge.setStyleSheet("""
QLabel{
    background:#00D4FF;
    color:black;
    border-radius:8px;
    font-weight:bold;
    padding:4px;
}
""")

        self.footer = QLabel(metric.footer)

        self.setAttribute(Qt.WA_Hover)

        self.hovered = False

        self.border_alpha = 70

        self.glow_strength = 0

        ############################################################

        self.icon.setFont(

            QFont("Segoe UI Emoji", 17)

        )

        self.title.setFont(

            QFont("Segoe UI", 10, QFont.Bold)

        )

        self.value.setFont(

            QFont("Segoe UI", 22, QFont.Bold)

        )

        self.subtitle.setFont(

            QFont("Segoe UI", 9)

        )

        self.footer.setFont(

            QFont("Segoe UI", 8)

        )

        ############################################################

        self.title.setStyleSheet(

            "color:white;background:transparent;"

        )

        self.value.setStyleSheet(

            "color:#00F5FF;background:transparent;"

        )

        self.subtitle.setStyleSheet(

            "color:#A5B5C2;background:transparent;"

        )

        self.footer.setStyleSheet(

            "color:#7F98AA;background:transparent;"

        )

        ############################################################

        top = QHBoxLayout()

        top.addWidget(self.icon)

        top.addSpacing(6)

        top.addWidget(self.title)

        top.addStretch()

        ############################################################

        layout = QVBoxLayout(self)

        layout.setContentsMargins(

            14,

            12,

            14,

            12,

        )

        layout.setSpacing(3)

        layout.addLayout(top)

        layout.addStretch()

        layout.addWidget(self.value)

        layout.addWidget(self.subtitle)

        layout.addWidget(self.badge)

        layout.addStretch()

        layout.addWidget(self.footer)

        ############################################################

        self.glow = 0.0

        self.animation = QPropertyAnimation(

            self,

            b"windowOpacity",

        )

        self.animation.setDuration(450)

        self.animation.setStartValue(0.95)

        self.animation.setEndValue(1.0)

        self.animation.setEasingCurve(

            QEasingCurve.OutCubic

        )

        self.animation.start()

        ###########################################################################
    # Hover
    ###########################################################################

    def enterEvent(self, event):

        self.hovered = True

        self.update()

        super().enterEvent(event)

    def leaveEvent(self, event):

        self.hovered = False

        self.update()

        super().leaveEvent(event)

        ###########################################################################
    # Health Color
    ###########################################################################

    def _health_color(self):

        state = self.metric_data.state

        if state == HealthState.GOOD:

            return QColor(0,245,255)

        if state == HealthState.WARNING:

            return QColor(255,190,0)

        if state == HealthState.CRITICAL:

            return QColor(255,70,70)

        return QColor(130,130,130)
    
        ###########################################################################
    # Paint
    ###########################################################################

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(

            QPainter.Antialiasing

        )

        rect = self.rect().adjusted(

            1,

            1,

            -2,

            -2,

        )

        ###############################################################
        # Background Gradient
        ###############################################################

        gradient = QLinearGradient(

            0,

            0,

            0,

            rect.height(),

        )

        gradient.setColorAt(

            0,

            HUD_BG_TOP,

        )

        gradient.setColorAt(

            1,

            HUD_BG_BOTTOM,

        )

        painter.setPen(Qt.NoPen)

        painter.setBrush(

            gradient

        )

        painter.drawRoundedRect(

            rect,

            self.BORDER_RADIUS,

            self.BORDER_RADIUS,

        )

        ###############################################################
        # Outer Glow
        ###############################################################

        glow = self._health_color()

        glow.setAlpha(

            55 if self.hovered else 25

        )

        pen = QPen(

            glow,

            2,

        )

        painter.setPen(

            pen

        )

        painter.setBrush(

            Qt.NoBrush

        )

        painter.drawRoundedRect(

            rect,

            self.BORDER_RADIUS,

            self.BORDER_RADIUS,

        )

        ###############################################################
        # Corner Accents
        ###############################################################

        accent = self._health_color()

        accent.setAlpha(

            230

        )

        pen = QPen(

            accent,

            2,

        )

        painter.setPen(

            pen

        )

        s = 14

        # top-left
        painter.drawLine(

            10,

            10,

            10+s,

            10,

        )

        painter.drawLine(

            10,

            10,

            10,

            10+s,

        )

        # top-right
        painter.drawLine(

            rect.right()-10,

            10,

            rect.right()-10-s,

            10,

        )

        painter.drawLine(

            rect.right()-10,

            10,

            rect.right()-10,

            10+s,

        )

        # bottom-left
        painter.drawLine(

            10,

            rect.bottom()-10,

            10+s,

            rect.bottom()-10,

        )

        painter.drawLine(

            10,

            rect.bottom()-10,

            10,

            rect.bottom()-10-s,

        )

        # bottom-right
        painter.drawLine(

            rect.right()-10,

            rect.bottom()-10,

            rect.right()-10-s,

            rect.bottom()-10,

        )

        painter.drawLine(

            rect.right()-10,

            rect.bottom()-10,

            rect.right()-10,

            rect.bottom()-10-s,

        )

        super().paintEvent(event)


    ###############################################################################
# Animated Number Label
###############################################################################

class AnimatedValue(QLabel):

    def __init__(self, text="--", parent=None):

        super().__init__(text, parent)

        self._value = text

    def setAnimatedText(self, text):

        if text == self._value:
            return

        self._value = text

        self.setText(text)

        animation = QPropertyAnimation(
            self,
            b"windowOpacity",
        )

        animation.setDuration(180)
        animation.setStartValue(0.65)
        animation.setEndValue(1.0)
        animation.setEasingCurve(
            QEasingCurve.OutCubic
        )

        # keep reference
        self._animation = animation
        animation.start()

    ###############################################################################
# SYSTEM HEALTH PANEL
###############################################################################


class TelemetryPanel(BaseWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        hub=None,

        parent=None,

    ):

        self.hub = hub

        self.cards = {}

        super().__init__(parent)

        if self.hub is not None:

            self.hub.data_changed.connect(

                self._hub_changed

            )

            self.refresh()

    ###########################################################################
    # Initialize
    ###########################################################################

    def initialize(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(

            16,

            16,

            16,

            16,

        )

        root.setSpacing(14)

        #######################################################################
        # HEADER
        #######################################################################

        self.header = QLabel("SYSTEM HEALTH")
        self.health_score = QLabel("SYSTEM HEALTH : 100%")

        self.health_score.setAlignment(Qt.AlignCenter)

        self.health_score.setStyleSheet("""
QLabel{

    color:#7FEAFF;

    font-size:11pt;

    font-weight:bold;

}
""")

        root.addWidget(self.health_score) 

        self.header.setAlignment(

            Qt.AlignCenter

        )

        self.header.setFont(

            QFont(

                "Segoe UI",

                12,

                QFont.Bold,

            )

        )

        self.header.setStyleSheet(

            """
            QLabel{

                color:#00F5FF;

                background:transparent;

                letter-spacing:1px;

            }
            """

        )

        root.addWidget(

            self.header

        )

        #######################################################################
        # Cards Layout
        #######################################################################

        self.card_layout = QVBoxLayout()

        self.card_layout.setSpacing(10)

        #######################################################################
        # CPU
        #######################################################################

        cpu = Metric(

            icon="⚡",

            title="CPU",

            subtitle="Processor",

            footer="Waiting..."

        )

        self.cpu_card = MetricCard(cpu)

        self.cards["cpu"] = self.cpu_card

        self.card_layout.addWidget(

            self.cpu_card

        )

        #######################################################################
        # RAM
        #######################################################################

        ram = Metric(

            icon="🧠",

            title="MEMORY",

            subtitle="System RAM",

            footer="Waiting..."

        )

        self.ram_card = MetricCard(ram)

        self.cards["ram"] = self.ram_card

        self.card_layout.addWidget(

            self.ram_card

        )

        #######################################################################
        # DISK
        #######################################################################

        disk = Metric(

            icon="💾",

            title="STORAGE",

            subtitle="SSD",

            footer="Waiting..."

        )

        self.disk_card = MetricCard(disk)

        self.cards["disk"] = self.disk_card

        self.card_layout.addWidget(

            self.disk_card

        )

        #######################################################################
        # BATTERY
        #######################################################################

        battery = Metric(

            icon="🔋",

            title="BATTERY",

            subtitle="Power",

            footer="Waiting..."

        )

        self.battery_card = MetricCard(battery)

        self.cards["battery"] = self.battery_card

        self.card_layout.addWidget(

            self.battery_card

        )

        #######################################################################
        # NETWORK
        #######################################################################

        network = Metric(

            icon="🌐",

            title="NETWORK",

            subtitle="Connectivity",

            footer="Waiting..."

        )

        self.network_card = MetricCard(network)

        self.cards["network"] = self.network_card

        self.card_layout.addWidget(

            self.network_card

        )

        #######################################################################
        # ACTIVE WINDOW
        #######################################################################

        active = Metric(

            icon="🖥",

            title="ACTIVE",

            subtitle="Foreground",

            footer="Waiting..."

        )

        self.active_card = MetricCard(active)

        self.cards["active"] = self.active_card

        self.card_layout.addWidget(

            self.active_card

        )

        #######################################################################

        root.addLayout(

            self.card_layout

        )

        root.addStretch()

    ###########################################################################
    # Helper
    ###########################################################################

    def _update_card(

        self,

        name,

        value,

        subtitle,

        footer,

        state,

    ):

        card = self.cards[name]

        card.value.setAnimatedText(

            str(value)

        )

        card.subtitle.setText(

            subtitle

        )

        card.footer.setText(

            footer

        )

        ###############################################################

        if state == HealthState.GOOD:

         color = "#00F5FF"

         badge = "#00F5FF"

         text = "NORMAL"

        elif state == HealthState.WARNING:

         color = "#FFC300"

         badge = "#FFC300"

         text = "WARNING"

        elif state == HealthState.CRITICAL:

         color = "#FF5555"

         badge = "#FF5555"

         text = "CRITICAL"

        else:

         color = "#808080"

         badge = "#808080"

         text = "OFFLINE"

        
        card.badge.setText(text)

        card.badge.setStyleSheet(f"""
QLabel{{
    background:{badge};
    color:black;
    border-radius:8px;
    padding:4px;
    font-weight:bold;
}}
""")

        ###############################################################

        card.value.setStyleSheet(

            f"""

            QLabel{{

                color:{color};

                background:transparent;

            }}

            """

        )
        card.metric_data.state = state

        card.update()

        card.animation.stop()

        card.animation.start()


        ###########################################################################
    # Hub Updates
    ###########################################################################

    def _hub_changed(self, key):

        interesting = (

            "system.",

            "battery.",

            "network.",

            "process.",

            "window.",

        )

        if key.startswith(interesting):

            self.refresh()

    ###########################################################################
    # Health Helpers
    ###########################################################################

    def _cpu_state(self, value):

        try:

            value = float(value)

        except Exception:

            return HealthState.OFFLINE

        if value < 50:

            return HealthState.GOOD

        if value < 80:

            return HealthState.WARNING

        return HealthState.CRITICAL

    def _memory_state(self, value):

        try:

            value = float(value)

        except Exception:

            return HealthState.OFFLINE

        if value < 60:

            return HealthState.GOOD

        if value < 85:

            return HealthState.WARNING

        return HealthState.CRITICAL

    def _battery_state(self, value):

        try:

            value = float(value)

        except Exception:

            return HealthState.OFFLINE

        if value > 50:

            return HealthState.GOOD

        if value > 20:

            return HealthState.WARNING

        return HealthState.CRITICAL

    ###########################################################################
    # Refresh
    ###########################################################################

    def refresh(self):

        if self.hub is None:

            return

        ###############################################################
        # Raw Hub Values
        ###############################################################

        cpu = self.hub.get(

            "system.cpu",

            0,

        )

        memory = self.hub.get(

            "system.memory",

            0,

        )

        battery = self.hub.get(

            "battery.percent",

            0,

        )

        charging = self.hub.get(

            "battery.charging",

            False,

        )

        connected = self.hub.get(

            "network.connected",

            False,

        )

        process_count = self.hub.get(

            "process.count",

            0,

        )

        active_window = self.hub.get(

            "window.active",

            "Desktop",

        )

        ###############################################################
        # CPU
        ###############################################################

        cpu_state = self._cpu_state(cpu)

        self._update_card(

            "cpu",

            f"{cpu}%",

            "Processor Usage",

            "Normal"
            if cpu_state == HealthState.GOOD
            else "High Load",

            cpu_state,

        )

        ###############################################################
        # MEMORY
        ###############################################################

        memory_state = self._memory_state(memory)

        self._update_card(

            "ram",

            f"{memory}%",

            "System Memory",

            f"{process_count} Processes",

            memory_state,

        )

        ###############################################################
        # STORAGE
        ###############################################################

        self._update_card(

            "disk",

            "SSD",

            "Healthy",

            "Monitoring",

            HealthState.GOOD,

        )

        ###############################################################
        # BATTERY
        ###############################################################

        battery_state = self._battery_state(

            battery

        )

        self._update_card(

            "battery",

            f"{battery}%",

            "Charging"

            if charging

            else "Battery",

            "Power Connected"

            if charging

            else "Running",

            battery_state,

        )

        ###############################################################
        # NETWORK
        ###############################################################

        self._update_card(

            "network",

            "ONLINE"

            if connected

            else "OFFLINE",

            "Internet",

            "Connected"

            if connected

            else "Disconnected",

            HealthState.GOOD

            if connected

            else HealthState.CRITICAL,

        )

        ###############################################################
        # ACTIVE WINDOW
        ###############################################################

        self._update_card(

            "active",

            active_window,

            "Foreground App",

            "Current Session",

            HealthState.GOOD,

        )

        self._calculate_health(

    float(cpu),

    float(memory),

    float(battery),

    connected,

)

    ###############################################################################
# Overall Health
###############################################################################

    def _calculate_health(

    self,

    cpu,

    memory,

    battery,

    connected,

):

     score = 100

     score -= max(cpu - 40, 0) * 0.5

     score -= max(memory - 60, 0) * 0.4

     if battery < 25:
        score -= 20

     if not connected:
        score -= 10

     score = max(0, min(100, int(score)))

     self.health_score.setText(

        f"SYSTEM HEALTH : {score}%"

    )
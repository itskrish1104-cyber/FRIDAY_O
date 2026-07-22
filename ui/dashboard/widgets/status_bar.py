"""
===============================================================================

FRIDAY OS V6

Status Bar

Top command/status bar.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QHBoxLayout,
)

from datetime import datetime


class StatusBar(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        hub,

    ):

        super().__init__()

        self.hub = hub

        ###############################################################

        self.logo = None

        self.time = None

        self.cpu = None

        self.ram = None

        self.battery = None

        self.network = None

        ###############################################################

        self._build()

        ###############################################################

        self.timer = QTimer(self)

        self.timer.setInterval(1000)

        self.timer.timeout.connect(

            self._update_time

        )

        self.timer.start()

        ###############################################################

        self.hub.data_changed.connect(

            self._hub_changed

        )

        ###############################################################

        self._update_time()

        self.refresh()

    ###########################################################################
    # Build
    ###########################################################################

    def _build(self):

        layout = QHBoxLayout(

            self

        )

        layout.setContentsMargins(

            12,

            10,

            12,

            10,

        )

        layout.setSpacing(

            20

        )

        ###############################################################

        self.logo = QLabel(

            "FRIDAY"

        )

        self.logo.setObjectName(

            "StatusLogo"

        )

        ###############################################################

        layout.addWidget(

            self.logo

        )

        layout.addStretch()

        ###############################################################

        self.cpu = QLabel()

        self.ram = QLabel()

        self.battery = QLabel()

        self.network = QLabel()

        self.time = QLabel()

        ###############################################################

        for label in (

            self.cpu,

            self.ram,

            self.battery,

            self.network,

            self.time,

        ):

            label.setAlignment(

                Qt.AlignCenter

            )

            layout.addWidget(

                label

            )

    ###########################################################################
    # Hub Changed
    ###########################################################################

    def _hub_changed(

        self,

        key,

    ):

        if key.startswith(

            (

                "system.",

                "battery.",

                "network.",

            )

        ):

            self.refresh()

    ###########################################################################
    # Refresh
    ###########################################################################

    def refresh(self):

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

            "--",

        )

        ###############################################################

        self.cpu.setText(

            f"CPU {cpu}%"

        )

        self.ram.setText(

            f"RAM {ram}%"

        )

        self.battery.setText(

            f"BAT {battery}%"

        )

        ###############################################################

        connected = self.hub.get(

            "network.connected",

            False,

        )

        self.network.setText(

            "WiFi"

            if connected

            else

            "Offline"

        )

    ###########################################################################
    # Time
    ###########################################################################

    def _update_time(self):

        self.time.setText(

            datetime.now().strftime(

                "%H:%M:%S"

            )

        )
"""
===============================================================================

FRIDAY OS

Data Hub

Central live data manager.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import QObject, Signal, QTimer

from core.monitor.system_monitor import SystemMonitor
from core.monitor.activity_monitor import ActivityMonitor
from core.state.system_state import SystemState


class DataHub(QObject):

    ###########################################################################
    # Signals
    ###########################################################################

    updated = Signal(SystemState)

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.state = SystemState()

        self.system = SystemMonitor()

        self.activity = ActivityMonitor()

        ###############################################################

        self.timer = QTimer()

        self.timer.timeout.connect(

            self.update

        )

        self.timer.start(

            1000

        )

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        ###############################################################
        # System
        ###############################################################

        system = self.system.update()

        self.state.cpu = system["cpu"]

        self.state.disk = system["disk"]

        self.state.memory.percent = system["ram_percent"]

        self.state.memory.used = system["ram_used"]

        self.state.memory.total = system["ram_total"]

        self.state.network.upload = system["upload"]

        self.state.network.download = system["download"]

        self.state.battery.percent = system["battery"]

        self.state.battery.charging = system["charging"]

        ###############################################################
        # Activity
        ###############################################################

        activity = self.activity.update()

        self.state.activity.active_app = activity.get(

            "active_app",

            "Unknown",

        )

        self.state.activity.active_window = activity.get(

            "active_window",

            "",

        )

        ###############################################################

        self.updated.emit(

            self.state

        )
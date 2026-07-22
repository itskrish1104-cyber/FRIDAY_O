"""
===============================================================================

FRIDAY OS

System Monitor

Provides live system information.

===============================================================================
"""

from __future__ import annotations

import psutil

from PySide6.QtCore import QObject, QTimer, Signal


class SystemMonitor(QObject):

    """
    Live operating system monitor.
    """

    updated = Signal(dict)

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.timer = QTimer(self)

        self.timer.timeout.connect(self.refresh)

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        self.refresh()

        self.timer.start(1000)

    ###########################################################################
    # Refresh
    ###########################################################################

    def refresh(self):

        battery = psutil.sensors_battery()

        data = {

            "cpu": psutil.cpu_percent(),

            "ram": psutil.virtual_memory().percent,

            "disk": psutil.disk_usage("/").percent,

            "network": round(

                psutil.net_io_counters().bytes_sent
                / 1024
                / 1024,
                1,
            ),

            "battery": battery.percent if battery else -1,

        }

        self.updated.emit(data)
"""
===============================================================================

FRIDAY OS V6

Battery Monitor

Tracks battery information and publishes it to DataHub.

===============================================================================
"""

from __future__ import annotations

import psutil

from PySide6.QtCore import QObject
from PySide6.QtCore import QTimer


class BatteryMonitor(QObject):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, hub):

        super().__init__()

        self.hub = hub

        ###############################################################

        self.timer = QTimer(self)

        self.timer.setInterval(

            5000

        )

        self.timer.timeout.connect(

            self.update

        )

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        self.update()

        self.timer.start()

    ###########################################################################
    # Stop
    ###########################################################################

    def stop(self):

        self.timer.stop()

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        battery = psutil.sensors_battery()

        ###############################################################
        # Battery Not Available
        ###############################################################

        if battery is None:

            self.hub.set(

                "battery.available",

                False,

            )

            return

        ###############################################################
        # Publish
        ###############################################################

        self.hub.set(

            "battery.available",

            True,

        )

        self.hub.set(

            "battery.percent",

            round(

                battery.percent,

                1,

            ),

        )

        self.hub.set(

            "battery.charging",

            battery.power_plugged,

        )

        ###############################################################
        # Time Remaining
        ###############################################################

        secs = battery.secsleft

        if secs < 0:

            remaining = "Unknown"

        elif secs == psutil.POWER_TIME_UNLIMITED:

            remaining = "Charging"

        else:

            hours = secs // 3600

            minutes = (secs % 3600) // 60

            remaining = f"{hours}h {minutes}m"

        self.hub.set(

            "battery.remaining",

            remaining,

        )

    ###########################################################################
    # Running
    ###########################################################################

    def is_running(self):

        return self.timer.isActive()
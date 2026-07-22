"""
===============================================================================

FRIDAY OS V6

System Monitor

Collects live system statistics.

===============================================================================
"""

from __future__ import annotations

import platform
import psutil

from PySide6.QtCore import QObject, QTimer


class SystemMonitor(QObject):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, hub):

        super().__init__()

        self.hub = hub

        self.timer = QTimer(self)

        self.timer.setInterval(1000)

        self.timer.timeout.connect(self.update)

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

        ###############################################################
        # CPU
        ###############################################################

        self.hub.set(

            "system.cpu",

            round(

                psutil.cpu_percent(),

                1,

            ),

        )

        ###############################################################
        # RAM
        ###############################################################

        memory = psutil.virtual_memory()

        self.hub.set(

            "system.memory",

            round(

                memory.percent,

                1,

            ),

        )

        ###############################################################
        # Disk
        ###############################################################

        disk = psutil.disk_usage("/")

        self.hub.set(

            "system.disk",

            round(

                disk.percent,

                1,

            ),

        )

        ###############################################################
        # Network
        ###############################################################

        network = psutil.net_io_counters()

        self.hub.set(

            "system.network.sent",

            network.bytes_sent,

        )

        self.hub.set(

            "system.network.received",

            network.bytes_recv,

        )

        ###############################################################
        # Battery
        ###############################################################

        battery = psutil.sensors_battery()

        if battery is not None:

            self.hub.set(

                "system.battery",

                battery.percent,

            )

            self.hub.set(

                "system.charging",

                battery.power_plugged,

            )

        ###############################################################
        # Platform
        ###############################################################

        self.hub.set(

            "system.os",

            platform.system(),

        )

        self.hub.set(

            "system.hostname",

            platform.node(),

        )

        self.hub.set(

            "system.processor",

            platform.processor(),

        )

        ###############################################################
        # Uptime
        ###############################################################

        self.hub.set(

            "system.boot_time",

            psutil.boot_time(),

        )
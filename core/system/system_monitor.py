"""
===============================================================================

FRIDAY OS

System Monitor

Single source of realtime system information.

===============================================================================
"""

from __future__ import annotations

import time
import psutil

from PySide6.QtCore import (
    QObject,
    Signal,
    QTimer,
)


class SystemMonitor(QObject):

    ###########################################################################
    # Signals
    ###########################################################################

    updated = Signal(dict)

    ###########################################################################

    _instance = None

    ###########################################################################

    @classmethod
    def instance(cls):

        if cls._instance is None:

            cls._instance = cls()

        return cls._instance

    ###########################################################################

    def __init__(self):

        super().__init__()

        self.timer = QTimer()

        self.timer.timeout.connect(

            self.update_data

        )

        #
        # 1 second
        #

        self.timer.start(1000)

        #
        # Prime cpu measurement
        #

        psutil.cpu_percent(interval=None)

    ###########################################################################
    # Update
    ###########################################################################

    def update_data(self):

        vm = psutil.virtual_memory()

        disk = psutil.disk_usage("/")

        net = psutil.net_io_counters()

        battery = psutil.sensors_battery()

        data = {

            #######################################################

            "cpu": psutil.cpu_percent(interval=None),

            #######################################################

            "ram_percent": vm.percent,

            "ram_used": round(vm.used / (1024**3),1),

            "ram_total": round(vm.total / (1024**3),1),

            #######################################################

            "disk_percent": disk.percent,

            #######################################################

            "battery":

                battery.percent

                if battery

                else -1,

            #######################################################

            "network_sent":

                round(net.bytes_sent/(1024*1024),2),

            "network_recv":

                round(net.bytes_recv/(1024*1024),2),

            #######################################################

            "time":

                time.strftime("%H:%M:%S"),

        }

        self.updated.emit(data)
"""
===============================================================================

FRIDAY OS V6

Process Monitor

Tracks running applications and resource usage.

===============================================================================
"""

from __future__ import annotations

import psutil

from PySide6.QtCore import QObject, QTimer


class ProcessMonitor(QObject):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, hub):

        super().__init__()

        self.hub = hub

        self.timer = QTimer(self)

        self.timer.setInterval(2000)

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

        apps = []

        seen = set()

        for process in psutil.process_iter(

            [

                "pid",

                "name",

                "memory_percent",

                "cpu_percent",

            ]

        ):

            try:

                info = process.info

                ###############################################################
                # Name
                ###############################################################

                name = info.get("name")

                if not name:

                    continue

                ###############################################################
                # Remove duplicate process names
                ###############################################################

                if name in seen:

                    continue

                seen.add(name)

                ###############################################################
                # Safe CPU
                ###############################################################

                cpu = info.get("cpu_percent")

                if cpu is None:

                    cpu = 0.0

                ###############################################################
                # Safe Memory
                ###############################################################

                memory = info.get("memory_percent")

                if memory is None:

                    memory = 0.0

                ###############################################################
                # Store
                ###############################################################

                apps.append(

                    {

                        "name": name,

                        "pid": info.get("pid"),

                        "cpu": round(cpu, 1),

                        "memory": round(memory, 1),

                    }

                )

            except (

                psutil.NoSuchProcess,

                psutil.AccessDenied,

                psutil.ZombieProcess,

            ):

                continue

            except Exception:

                continue

        ###############################################################
        # Sort
        ###############################################################

        apps.sort(

            key=lambda app: app["cpu"],

            reverse=True,

        )

        ###############################################################
        # Store
        ###############################################################

        self.hub.set(

            "process.running",

            apps,

        )

        self.hub.set(

            "process.count",

            len(apps),

        )

    ###########################################################################
    # Get Running Apps
    ###########################################################################

    def running_apps(self):

        return self.hub.get(

            "process.running",

            [],

        )

    ###########################################################################
    # Process Count
    ###########################################################################

    def process_count(self):

        return self.hub.get(

            "process.count",

            0,

        )
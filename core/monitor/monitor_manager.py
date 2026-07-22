"""
===============================================================================

FRIDAY OS V6

Monitor Manager

Starts and manages all FRIDAY monitors.

===============================================================================
"""

from __future__ import annotations

from core.monitor.data_hub import DataHub
from core.monitor.system_monitor import SystemMonitor
from core.monitor.window_monitor import WindowMonitor
from core.monitor.process_monitor import ProcessMonitor
from core.activity.activity_engine import ActivityEngine
from core.monitor.battery_monitor import BatteryMonitor


class MonitorManager:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        ###############################################################

        self.hub = DataHub()

        ###############################################################

        self.system = SystemMonitor(self.hub)

        self.window = WindowMonitor(self.hub)

        self.process = ProcessMonitor(self.hub)

        ###############################################################

        self.activity = ActivityEngine(

            self.hub

        )

        ###############################################################
# Battery Monitor
###############################################################

        self.battery = BatteryMonitor(

          self.hub

)

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        self.system.start()

        # TEMPORARILY DISABLED
        # self.window.start()

        self.process.start()

        self.battery.stop()

    ###########################################################################
    # Stop
    ###########################################################################

    def stop(self):

        self.system.stop()

        

        self.process.stop()

        self.battery.start()

        self.window.stop()

    ###########################################################################
    # Getters
    ###########################################################################

    def data_hub(self):

        return self.hub

    ###########################################################################

    def activity_engine(self):

        return self.activity
    
    ###########################################################################
# Battery
###########################################################################

    def battery_monitor(self):

        return self.battery
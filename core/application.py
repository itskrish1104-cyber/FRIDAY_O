"""
===============================================================================

FRIDAY OS V6

Application Kernel

Central application controller.

===============================================================================
"""

from __future__ import annotations

import sys


from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer

from core.logger import Logger
from core.settings import Settings
from core.theme_manager import ThemeManager
from core.service_manager import ServiceManager
from core.boot.boot_manager import BootManager
from core.monitor.monitor_manager import MonitorManager
from core.startup_controller import StartupController
from core.animation_manager import AnimationManager
from ui.v6.window.main_window import MainWindow


class Application:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        ###############################################################
        # Qt
        ###############################################################

        self.qt = QApplication(sys.argv)

        ###############################################################
        # Managers
        ###############################################################

        self.logger = Logger()

        self.settings = Settings()

        self.theme = ThemeManager()

        self.services = ServiceManager(self)

        self.boot = BootManager()

        ###############################################################
# Monitor Manager
###############################################################

        self.monitors = MonitorManager()

        ###############################################################
        # Window
        ###############################################################

        self.window = MainWindow()

        ###############################################################
        # Startup Pipeline
        ###############################################################

        self.startup = StartupController(self)

        ###############################################################
        # State
        ###############################################################

        self.running = False


        self.animations = AnimationManager()


        ###############################################################
# Runtime
###############################################################

        self.runtime_timer = QTimer()

        self.runtime_timer.timeout.connect(

    self._update,

)

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        ###############################################################
        # Logger
        ###############################################################

        self.logger.info(
            "Starting FRIDAY..."
        )


        self.monitors.start()

        ###############################################################
        # Settings
        ###############################################################

        self.settings.load()

        ###############################################################
        # Theme
        ###############################################################

        self.theme.load()

        self.theme.apply(
            self.qt
        )

        ###############################################################
        # Services
        ###############################################################

        self.services.initialize()

        ###############################################################
# Runtime Loop
###############################################################

        self.runtime_timer.start(100)

        ###############################################################
        # Window
        ###############################################################

        self.window.show()

        ###############################################################
        # Startup Pipeline
        ###############################################################

        self.running = True

        QTimer.singleShot(
            100,
            self.startup.start,
        )

        ###############################################################

        return self.qt.exec()
    
    ###########################################################################
    # Shutdown
    ###########################################################################

    def shutdown(self):
        """
        Shutdown FRIDAY cleanly.
        """

        if not self.running:
            return

        self.logger.info(
            "Shutting down FRIDAY..."
        )

        ###############################################################
        # Stop Startup (if still running)
        ###############################################################

        if hasattr(self, "startup"):

            self.startup.stop()

        ###############################################################
        # Shutdown Services
        ###############################################################
        self.runtime_timer.stop()





        self.monitors.stop()





        self.services.shutdown()


        ###############################################################
        # State
        ###############################################################

        self.running = False

        self.logger.info(
            "Shutdown Complete."
        )

    ###########################################################################
    # Logger
    ###########################################################################

    def get_logger(self):

        return self.logger

    ###########################################################################
    # Settings
    ###########################################################################

    def get_settings(self):

        return self.settings

    ###########################################################################
    # Theme
    ###########################################################################

    def get_theme(self):

        return self.theme

    ###########################################################################
    # Services
    ###########################################################################

    def get_services(self):

        return self.services

    ###########################################################################
    # Boot Manager
    ###########################################################################

    def get_boot_manager(self):

        return self.boot

    ###########################################################################
    # Startup Controller
    ###########################################################################

    def get_startup_controller(self):

        return self.startup

    ###########################################################################
    # Main Window
    ###########################################################################

    def get_window(self):

        return self.window

    ###########################################################################
    # Qt Application
    ###########################################################################

    def qt_application(self):

        return self.qt

    ###########################################################################
    # Running
    ###########################################################################

    def is_running(self):

        return self.running
    
    ####################################################################

    def monitor_manager(self):

       return self.monitors

####################################################################

    def data_hub(self):

       return self.monitors.data_hub()
 
####################################################################

    def activity_engine(self):

       return self.monitors.activity_engine()
    


    ###########################################################################
# Runtime Update
###########################################################################

    def _update(self):

        if not self.running:

           return
        



    def animation_manager(self):

        return self.animations    

    ###############################################################
    # Services
    ###############################################################

        self.scheduler.update()
"""
===============================================================================

FRIDAY OS V6

Startup Controller

Coordinates the complete startup sequence.

===============================================================================
"""

from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QObject

from ui.presentation.presentation_controller import PresentationController


class StartupController(QObject):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, application):

        super().__init__()

        self.application = application

        self.window = application.get_window()

        self.boot = application.get_boot_manager()

        ###############################################################
        # Presentation
        ###############################################################

        self.presentation = PresentationController(

            self.window.presentation_page_widget()

        )

        ###############################################################
        # Callback
        ###############################################################

        self.on_finished: Callable[[], None] | None = None

        ###############################################################
        # Connections
        ###############################################################

        self.presentation.on_finished = self._presentation_finished

        self.boot.on_progress = self._boot_progress

        self.boot.on_finished = self._boot_finished

        self.boot.on_error = self._boot_error

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        self.window.show_presentation()

        self.presentation.start()

    ###########################################################################
    # Stop
    ###########################################################################

    def stop(self):

        self.presentation.stop()

        if hasattr(self.boot, "stop"):

            self.boot.stop()

    ###########################################################################
    # Restart
    ###########################################################################

    def restart(self):

        self.stop()

        self.start()

    ###########################################################################
    # Presentation Finished
    ###########################################################################

    def _presentation_finished(self):

        self.window.show_boot()

        boot_page = self.window.boot_page_widget()

        if hasattr(boot_page, "reset"):

            boot_page.reset()

        if hasattr(boot_page, "start_boot"):

            boot_page.start_boot()

        self.boot.run()

    ###########################################################################
    # Boot Progress
    ###########################################################################

    def _boot_progress(

        self,

        task,

        percent,

    ):

        boot_page = self.window.boot_page_widget()

        if hasattr(boot_page, "task_finished"):

            boot_page.task_finished(

                task.name,

                percent,

            )

    ###########################################################################
    # Boot Finished
    ###########################################################################

    def _boot_finished(self):

        boot_page = self.window.boot_page_widget()

        if hasattr(boot_page, "boot_complete"):

            boot_page.boot_complete()

        self.window.show_home()

        if self.on_finished is not None:

            self.on_finished()


    ###############################################################
# Start Live Monitoring
###############################################################

        self.application.monitors.start()

    ###########################################################################
    # Boot Error
    ###########################################################################

    def _boot_error(

        self,

        task,

    ):

        boot_page = self.window.boot_page_widget()

        if hasattr(boot_page, "task_failed"):

            boot_page.task_failed(

                task.name,

                task.error or "Unknown Error",

            )

    ###########################################################################
    # Running
    ###########################################################################

    def is_running(self):

        if hasattr(self.boot, "is_running"):

            return self.boot.is_running()

        return False

    ###########################################################################
    # Finished
    ###########################################################################

    def is_finished(self):

        if hasattr(self.boot, "is_finished"):

            return self.boot.is_finished()

        return self.presentation.is_finished()

    ###########################################################################
    # Getters
    ###########################################################################

    def presentation_controller(self):

        return self.presentation

    ###########################################################################

    def boot_manager(self):

        return self.boot
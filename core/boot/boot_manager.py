"""
===============================================================================

FRIDAY OS V6

Boot Manager

Asynchronous startup engine.

===============================================================================
"""

from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QObject, QTimer

from core.boot.boot_sequence import BOOT_SEQUENCE
from core.boot.boot_task import BootTask


class BootManager(QObject):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        ###############################################################

        self.tasks = BOOT_SEQUENCE

        self.current_index = -1

        self.current_task: BootTask | None = None

        self.progress = 0

        self.finished = False

        ###############################################################
        # Timer
        ###############################################################

        self.timer = QTimer()

        self.timer.setInterval(

            250

        )

        self.timer.timeout.connect(

            self._next_task

        )

        ###############################################################
        # Callbacks
        ###############################################################

        self.on_progress: Callable[[BootTask, int], None] | None = None

        self.on_finished: Callable[[], None] | None = None

        self.on_error: Callable[[BootTask], None] | None = None

    ###########################################################################
    # Reset
    ###########################################################################

    def reset(self):

        self.timer.stop()

        self.current_index = -1

        self.current_task = None

        self.progress = 0

        self.finished = False

        for task in self.tasks:

            task.reset()

    ###########################################################################
    # Start
    ###########################################################################

    def run(self):

        self.reset()

        self.timer.start()

    ###########################################################################
    # Execute Next Task
    ###########################################################################

    def _next_task(self):
        """
        Execute one boot task per timer tick.
        """

        ###############################################################
        # Finished
        ###############################################################

        if self.current_index >= len(self.tasks) - 1:

            self.timer.stop()

            self.finished = True

            if self.on_finished:

                self.on_finished()

            return

        ###############################################################
        # Next Task
        ###############################################################

        self.current_index += 1

        task = self.tasks[self.current_index]

        self.current_task = task

        ###############################################################
        # Execute
        ###############################################################

        success = task.run()

        ###############################################################
        # Progress
        ###############################################################

        self.progress = int(

            ((self.current_index + 1) / len(self.tasks)) * 100

        )

        ###############################################################
        # Callback
        ###############################################################

        if self.on_progress:

            self.on_progress(

                task,

                self.progress,

            )

        ###############################################################
        # Error
        ###############################################################

        if not success:

            self.timer.stop()

            self.finished = True

            if self.on_error:

                self.on_error(task)

            return

    ###########################################################################
    # Stop
    ###########################################################################

    def stop(self):

        self.timer.stop()

        self.finished = True

    ###########################################################################
    # Status
    ###########################################################################

    def is_running(self):

        return self.timer.isActive()

    ###########################################################################
    # Status
    ###########################################################################

    def is_finished(self):

        return self.finished

    ###########################################################################
    # Current Task
    ###########################################################################

    def current(self):

        return self.current_task

    ###########################################################################
    # Progress
    ###########################################################################

    def current_progress(self):

        return self.progress

    ###########################################################################
    # Remaining
    ###########################################################################

    def remaining(self):

        return len(self.tasks) - (self.current_index + 1)
"""
===============================================================================

FRIDAY OS V6

Window Monitor

Non-blocking active window monitor.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import QObject
from PySide6.QtCore import QThread
from PySide6.QtCore import QTimer

from core.monitor.window_worker import WindowWorker


class WindowMonitor(QObject):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, hub):

        super().__init__()

        self.hub = hub

        ###############################################################

        self.thread = QThread()

        self.worker = WindowWorker()

        self.worker.moveToThread(

            self.thread

        )

        ###############################################################

        self.timer = QTimer()

        self.timer.setInterval(

            1000

        )

        self.timer.moveToThread(

            self.thread

        )

        ###############################################################

        self.thread.started.connect(

            self.timer.start

        )

        self.timer.timeout.connect(

            self.worker.poll

        )

        self.worker.updated.connect(

            self._update

        )

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        if not self.thread.isRunning():

            self.thread.start()

    ###########################################################################
    # Stop
    ###########################################################################

    def stop(self):

        self.timer.stop()

        self.thread.quit()

        self.thread.wait()

    ###########################################################################
    # Update
    ###########################################################################

    def _update(

        self,

        data,

    ):

        self.hub.set(

            "window.app",

            data.get(

                "app",

                "",

            ),

        )

        self.hub.set(

            "window.title",

            data.get(

                "title",

                "",

            ),

        )
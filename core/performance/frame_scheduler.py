"""
===============================================================================

FRIDAY OS

Frame Scheduler

Single animation loop for the entire application.

===============================================================================
"""

from __future__ import annotations

import time

from PySide6.QtCore import (
    QObject,
    QTimer,
    Signal,
)


class FrameScheduler(QObject):

    ###########################################################################
    # Signals
    ###########################################################################

    frame = Signal(float)

    ###########################################################################
    # Singleton
    ###########################################################################

    _instance = None

    @classmethod
    def instance(cls):

        if cls._instance is None:

            cls._instance = cls()

        return cls._instance

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.timer = QTimer()

        self.timer.timeout.connect(
            self._tick
        )

        self.timer.start(16)

        self.last_time = time.perf_counter()

        self.frame_count = 0

        self.fps = 0

        self.fps_timer = time.perf_counter()

    ###########################################################################
    # Tick
    ###########################################################################

    def _tick(self):

        now = time.perf_counter()

        dt = now - self.last_time

        self.last_time = now

        self.frame.emit(dt)

        self.frame_count += 1

        if now - self.fps_timer >= 1.0:

            self.fps = self.frame_count

            self.frame_count = 0

            self.fps_timer = now

    ###########################################################################
    # API
    ###########################################################################

    def get_fps(self):

        return self.fps
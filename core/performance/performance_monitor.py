"""
===============================================================================

FRIDAY OS

Performance Monitor

===============================================================================
"""

from __future__ import annotations

import os
import time

import psutil

from PySide6.QtCore import (
    QObject,
    QTimer,
    Signal,
)


class PerformanceMonitor(QObject):

    ###########################################################################
    # Signals
    ###########################################################################

    updated = Signal(dict)

    ###########################################################################

    _instance = None

    @classmethod
    def instance(cls):

        if cls._instance is None:

            cls._instance = cls()

        return cls._instance

    ###########################################################################

    def __init__(self):

        super().__init__()

        self.process = psutil.Process(os.getpid())

        self.timer = QTimer()

        self.timer.timeout.connect(
            self.update
        )

        self.timer.start(1000)

        self.frame_time = 0.0

        self.paint_time = 0.0

        self.draw_calls = 0

        self.fps = 0

    ###########################################################################

    def update(self):

        memory = self.process.memory_info().rss / 1024 / 1024

        cpu = self.process.cpu_percent()

        self.updated.emit({

            "cpu": cpu,

            "memory": round(memory, 1),

            "fps": self.fps,

            "frame_time": round(self.frame_time, 2),

            "paint_time": round(self.paint_time, 2),

            "draw_calls": self.draw_calls,

        })
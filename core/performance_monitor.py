"""
===============================================================================

FRIDAY OS

File: performance_monitor.py

Purpose:
Monitor the internal performance of the FRIDAY Engine.

This class DOES NOT monitor system CPU or RAM.
Those belong to the System Monitor service.

It measures:

• Startup time
• FPS
• Frame time
• Render time
• Published events

===============================================================================
"""

from __future__ import annotations

import time

from collections import deque
from threading import RLock


class PerformanceMonitor:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self._lock = RLock()

        self._startup = time.perf_counter()

        self._frame_times = deque(maxlen=300)

        self._render_times = deque(maxlen=300)

        self._events = 0

    ###########################################################################
    # Frame
    ###########################################################################

    def add_frame(
        self,
        milliseconds: float,
    ) -> None:

        with self._lock:

            self._frame_times.append(milliseconds)

    ###########################################################################
    # Render
    ###########################################################################

    def add_render(
        self,
        milliseconds: float,
    ) -> None:

        with self._lock:

            self._render_times.append(milliseconds)

    ###########################################################################
    # Event
    ###########################################################################

    def event_published(self) -> None:

        with self._lock:

            self._events += 1

    ###########################################################################
    # FPS
    ###########################################################################

    @property
    def fps(self) -> float:

        with self._lock:

            if not self._frame_times:

                return 0.0

            average = sum(self._frame_times) / len(self._frame_times)

            if average <= 0:

                return 0.0

            return round(

                1000 / average,

                2,

            )

    ###########################################################################
    # Average Frame Time
    ###########################################################################

    @property
    def frame_time(self) -> float:

        with self._lock:

            if not self._frame_times:

                return 0.0

            return round(

                sum(self._frame_times)

                / len(self._frame_times),

                3,

            )

    ###########################################################################
    # Average Render Time
    ###########################################################################

    @property
    def render_time(self) -> float:

        with self._lock:

            if not self._render_times:

                return 0.0

            return round(

                sum(self._render_times)

                / len(self._render_times),

                3,

            )

    ###########################################################################
    # Uptime
    ###########################################################################

    @property
    def uptime(self) -> float:

        return round(

            time.perf_counter()

            - self._startup,

            2,

        )

    ###########################################################################
    # Snapshot
    ###########################################################################

    def snapshot(self) -> dict:

        return {

            "fps": self.fps,

            "frame_time": self.frame_time,

            "render_time": self.render_time,

            "events": self._events,

            "uptime": self.uptime,

        }


###############################################################################
# Singleton
###############################################################################

performance_monitor = PerformanceMonitor()
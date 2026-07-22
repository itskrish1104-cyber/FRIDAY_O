"""
===============================================================================

FRIDAY OS

Render Profiler

Measures render time of every layer.

===============================================================================
"""

from __future__ import annotations

import time


class RenderProfiler:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.reset()

    ###########################################################################
    # Reset
    ###########################################################################

    def reset(self):

        self.total_time = 0.0

        self.draw_calls = 0

        self.layer_times = {}

    ###########################################################################
    # Profile One Layer
    ###########################################################################

    def profile(
        self,
        name,
        callback,
    ):

        start = time.perf_counter()

        callback()

        elapsed = (

            time.perf_counter() - start

        ) * 1000

        self.layer_times[name] = elapsed

        self.total_time += elapsed

        self.draw_calls += 1

    ###########################################################################
    # API
    ###########################################################################

    def report(self):

        return {

            "total": round(

                self.total_time,

                3,

            ),

            "draw_calls": self.draw_calls,

            "layers": {

                k: round(v, 3)

                for k, v in self.layer_times.items()

            }

        }
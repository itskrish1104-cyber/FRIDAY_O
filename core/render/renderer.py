"""
===============================================================================

FRIDAY OS

Renderer V2

High-performance rendering pipeline.

===============================================================================
"""

from __future__ import annotations
from core.render.render_profiler import RenderProfiler

import time

from PySide6.QtGui import (
    QPainter,
    QPixmap,
)

from core.render.render_cache import RenderCache


class Renderer:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.layers = []

        self.cache = RenderCache()

        self.render_time = 0.0

        self.draw_calls = 0

        self.profiler = RenderProfiler()

    ###########################################################################
    # Layer Management
    ###########################################################################

    def add(self, layer):

        self.layers.append(layer)

    ###########################################################################

    def clear(self):

        self.layers.clear()

        self.cache.clear()

    ###########################################################################

    def invalidate(self):

        self.cache.clear()

    ###########################################################################
    # Render
    ###########################################################################
    
    def render(
        self,
        painter,
        state,
    ):

        start = time.perf_counter()

        self.profiler.reset()

        self.draw_calls = 0

        self._begin_frame()

        self._draw_background()

        self._draw_grid()

        self._draw_glow()

        self._draw_rings()

        self._draw_radar()

        self._draw_nodes()

        self._draw_core()

        self._draw_debug()

        self._end_frame()

        self.painter.end()

        ###############################################################
        # Static Pass
        ###############################################################

        self._render_static(
            painter,
            state,
        )

        ###############################################################
        # Dynamic Pass
        ###############################################################

        self._render_dynamic(
            painter,
            state,
        )

        ###############################################################

        self.render_time = (

            time.perf_counter() - start

        ) * 1000


        print(

        self.profiler.report()

)

    ###########################################################################
    # Static Pass
    ###########################################################################

    def _render_static(
        self,
        painter,
        state,
    ):

        key = (

            state.width,

            state.height,

        )

        pixmap = self.cache.get(key)

        if pixmap is None:

            pixmap = QPixmap(

                state.width,

                state.height,

            )

            pixmap.fill(0)

            p = QPainter(pixmap)

            p.setRenderHint(

                QPainter.Antialiasing,

                True,

            )

            p.translate(

                state.width / 2,

                state.height / 2,

            )

            for layer in self.layers:

                if getattr(

                    layer,

                    "static",

                    False,

                ):

                    layer.render(

                        p,

                        state,

                    )

                    self.draw_calls += 1

            p.end()

            self.cache.set(

                key,

                pixmap,

            )

        painter.drawPixmap(

            0,

            0,

            pixmap,

        )

    ###########################################################################
    # Dynamic Pass
    ###########################################################################

    def _render_dynamic(
        self,
        painter,
        state,
    ):

        for layer in self.layers:

            if getattr(

                layer,

                "static",

                False,

            ):

                continue

            self.profiler.profile(

            layer.__class__.__name__,

            lambda: layer.render(

        painter,

        state,

    ),

)

            self.draw_calls += 1

    ###########################################################################
    # API
    ###########################################################################

    def get_render_time(self):

        return self.render_time

    ###########################################################################

    def get_draw_calls(self):

        return self.draw_calls
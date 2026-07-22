"""
===============================================================================

FRIDAY OS V6

Reactor Renderer

High-performance layered rendering engine.

===============================================================================
"""

from __future__ import annotations

import time

from PySide6.QtGui import QPainter

from ui.v6.reactor.layer import Layer
from ui.v6.reactor.render_state import RenderState


class ReactorRenderer:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.layers: list[Layer] = []

        self.frame_time = 0.0

        self.draw_calls = 0

        self.enabled = True

    ###########################################################################
    # Layer Management
    ###########################################################################

    def add_layer(
        self,
        layer: Layer,
    ) -> None:

        self.layers.append(layer)

    ###########################################################################

    def remove_layer(
        self,
        layer: Layer,
    ) -> None:

        if layer in self.layers:

            self.layers.remove(layer)

    ###########################################################################

    def clear(self) -> None:

        self.layers.clear()

    ###########################################################################
    # Rendering
    ###########################################################################

    def render(
        self,
        painter: QPainter,
        state: RenderState,
    ) -> None:

        if not self.enabled:

            return

        start = time.perf_counter()

        self.draw_calls = 0

        ###############################################################
        # Render every enabled layer
        ###############################################################

        for layer in self.layers:

            if not layer.enabled:

                continue

            layer.update(state)

            layer.render(

                painter,

                state,

            )

            self.draw_calls += 1

        ###############################################################

        self.frame_time = (

            time.perf_counter()

            - start

        ) * 1000

    ###########################################################################
    # API
    ###########################################################################

    def get_frame_time(self) -> float:

        return self.frame_time

    ###########################################################################

    def get_draw_calls(self) -> int:

        return self.draw_calls

    ###########################################################################

    def enable(self):

        self.enabled = True

    ###########################################################################

    def disable(self):

        self.enabled = False
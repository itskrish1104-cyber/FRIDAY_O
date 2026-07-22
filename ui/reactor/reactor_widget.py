"""
===============================================================================

FRIDAY OS V6

Reactor Widget

Purpose:
Main AI Reactor widget.

Responsibilities:
- Own the animation timer
- Own the renderer
- Trigger repaint
- Never contain drawing logic

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QSizePolicy, QWidget

from ui.reactor.reactor_renderer import ReactorRenderer


class ReactorWidget(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setObjectName("ReactorWidget")

        self.setAttribute(Qt.WA_OpaquePaintEvent, True)

        self.setAttribute(Qt.WA_StyledBackground, True)

        self.setMinimumSize(500, 500)

        self.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Expanding,

        )

        ###############################################################
        # Renderer
        ###############################################################

        self.renderer = ReactorRenderer()

        ###############################################################
        # Animation Timer
        ###############################################################

        self.timer = QTimer(self)

        self.timer.setInterval(16)          # ~60 FPS

        self.timer.timeout.connect(self._tick)

        self.timer.start()

    ###########################################################################
    # Tick
    ###########################################################################

    def _tick(self):

        self.renderer.update()

        self.update()

    ###########################################################################
    # Paint
    ###########################################################################

    def paintEvent(self, event):

        self.renderer.render(

            self,

            event,

        )

    ###########################################################################
    # Resize
    ###########################################################################

    def resizeEvent(self, event):

        super().resizeEvent(event)

        self.update()

    ###########################################################################
    # Show
    ###########################################################################

    def showEvent(self, event):

        if not self.timer.isActive():

            self.timer.start()

        super().showEvent(event)

    ###########################################################################
    # Hide
    ###########################################################################

    def hideEvent(self, event):

        self.timer.stop()

        super().hideEvent(event)

    ###########################################################################
    # Public API
    ###########################################################################

    def start(self):

        if not self.timer.isActive():

            self.timer.start()

    def stop(self):

        if self.timer.isActive():

            self.timer.stop()

    def is_running(self):

        return self.timer.isActive()
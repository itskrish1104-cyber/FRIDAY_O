"""
===============================================================================

FRIDAY OS V6

Home Scene Layout

Builds the visual structure of the Home Scene.

Contains NO styling.
Contains NO engine logic.
Contains NO animations.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt

from PySide6.QtWidgets import (
    QLabel,
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
)


class HomeLayout:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, scene):

        self.scene = scene

    ###########################################################################
    # Build
    ###########################################################################

    def build(self):

        root = QVBoxLayout(self.scene.scene())

        root.setContentsMargins(40, 30, 40, 30)

        root.setSpacing(24)

        #######################################################################
        # Command Bar Placeholder
        #######################################################################

        self.command_bar = QFrame()

        self.command_bar.setObjectName("CommandBar")

        self.command_bar.setFixedHeight(64)

        root.addWidget(self.command_bar)

        #######################################################################
        # Center Area
        #######################################################################

        center = QHBoxLayout()

        center.setSpacing(30)

        #######################################################################
        # Left Telemetry
        #######################################################################

        self.left_panel = QFrame()

        self.left_panel.setObjectName("TelemetryPanel")

        self.left_panel.setMinimumWidth(260)

        center.addWidget(self.left_panel)

        #######################################################################
        # Reactor Area
        #######################################################################

        self.reactor = QLabel("AI REACTOR")

        self.reactor.setAlignment(Qt.AlignCenter)

        self.reactor.setObjectName("Reactor")

        center.addWidget(

            self.reactor,

            1,

        )

        #######################################################################
        # Right Panel
        #######################################################################

        self.right_panel = QFrame()

        self.right_panel.setObjectName("AIPanel")

        self.right_panel.setMinimumWidth(260)

        center.addWidget(self.right_panel)

        #######################################################################

        root.addLayout(center, 1)

        #######################################################################
        # Timeline
        #######################################################################

        self.timeline = QFrame()

        self.timeline.setObjectName("Timeline")

        self.timeline.setFixedHeight(180)

        root.addWidget(self.timeline)

        #######################################################################
        # Console
        #######################################################################

        self.console = QFrame()

        self.console.setObjectName("Console")

        self.console.setFixedHeight(160)

        root.addWidget(self.console)
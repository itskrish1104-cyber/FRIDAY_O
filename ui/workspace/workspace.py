"""
===============================================================================

FRIDAY OS

File:
workspace.py

Purpose:
Universal workspace container.

Every scene in FRIDAY is hosted inside a Workspace.

The workspace owns:

• Overlay Layer
• HUD Layer
• Scene Layer

Nothing draws directly on the window.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QStackedLayout,
)

from PySide6.QtCore import Qt


class Workspace(QWidget):

    """
    Root UI workspace.

    Every scene lives here.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.setObjectName("Workspace")

        self.setAttribute(

            Qt.WA_StyledBackground,

            True,

        )

        self._build()

    ###########################################################################
    # Build
    ###########################################################################

    def _build(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(

            0,

            0,

            0,

            0,

        )

        root.setSpacing(0)

        ###############################################################

        self.layers = QStackedLayout()

        self.layers.setStackingMode(

            QStackedLayout.StackAll

        )

        ###############################################################

        self.scene_layer = QWidget()

        self.scene_layer.setObjectName(

            "SceneLayer"

        )

        ###############################################################

        self.hud_layer = QWidget()

        self.hud_layer.setObjectName(

            "HUDLayer"

        )

        ###############################################################

        self.overlay_layer = QWidget()

        self.overlay_layer.setObjectName(

            "OverlayLayer"

        )

        ###############################################################

        self.layers.addWidget(

            self.scene_layer

        )

        self.layers.addWidget(

            self.hud_layer

        )

        self.layers.addWidget(

            self.overlay_layer

        )

        ###############################################################

        root.addLayout(

            self.layers

        )

    ###########################################################################
    # API
    ###########################################################################

    def scene(self):

        return self.scene_layer

    def hud(self):

        return self.hud_layer

    def overlay(self):

        return self.overlay_layer
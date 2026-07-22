"""
===============================================================================

FRIDAY OS V6

Dashboard

Main dashboard container.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtWidgets import (
    QWidget,
    QGridLayout,
)

from ui.dashboard.widgets.status_bar import StatusBar
from ui.dashboard.widgets.context_panel import ContextPanel
from ui.dashboard.widgets.activity_panel import ActivityPanel
from ui.dashboard.widgets.reactor_panel import ReactorPanel
from ui.dashboard.widgets.system_panel import SystemPanel


class Dashboard(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        hub,

    ):

        super().__init__()

        self.hub = hub

        ###############################################################

        self.status = StatusBar(

            hub

        )

        self.system = SystemPanel(

            hub

        )

        self.activity = ActivityPanel(

            hub

        )

        self.context = ContextPanel(

            hub

        )

        self.reactor = ReactorPanel(

            hub

        )

        ###############################################################

        self._build()

    ###########################################################################
    # Build
    ###########################################################################

    def _build(self):

        layout = QGridLayout(

            self

        )

        layout.setContentsMargins(

            16,

            16,

            16,

            16,

        )

        layout.setHorizontalSpacing(

            20

        )

        layout.setVerticalSpacing(

            20

        )

        ###############################################################

        layout.addWidget(

            self.status,

            0,

            0,

            1,

            3,

        )

        ###############################################################

        layout.addWidget(

            self.activity,

            1,

            0,

        )

        ###############################################################

        layout.addWidget(

            self.reactor,

            1,

            1,

        )

        ###############################################################

        layout.addWidget(

            self.context,

            1,

            2,

        )

        ###############################################################

        layout.addWidget(

            self.system,

            2,

            0,

            1,

            3,

        )

        ###############################################################

        layout.setColumnStretch(

            0,

            3,

        )

        layout.setColumnStretch(

            1,

            5,

        )

        layout.setColumnStretch(

            2,

            3,

        )

        layout.setRowStretch(

            1,

            1,

        )
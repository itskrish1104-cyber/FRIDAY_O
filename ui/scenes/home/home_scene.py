"""
===============================================================================

FRIDAY OS V6
Home Scene

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QSizePolicy,
)

from ui.widgets.command_bar.command_bar import CommandBar
from ui.panels.telemetry_panel import TelemetryPanel
from ui.reactor.reactor_widget import ReactorWidget
from ui.widgets.timeline import TimelineWidget
from ui.widgets.ai_panel import AIPanel
from ui.widgets.developer_console import DeveloperConsole


class HomeScene(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.hub = None

        self.setObjectName("HomeScene")
        self.setMinimumSize(1500, 900)

        self.dashboard_widgets = []

        self._build_ui()

    ###########################################################################
    # Build UI
    ###########################################################################

    def _build_ui(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(
            24,
            18,
            24,
            18,
        )

        root.setSpacing(18)

        #######################################################################
        # Command Bar
        #######################################################################

        self.command_bar = CommandBar(self.hub)

        root.addWidget(self.command_bar)

        #######################################################################
        # Dashboard Row
        #######################################################################

        dashboard = QHBoxLayout()

        dashboard.setSpacing(18)

        #######################################################################
        # LEFT COLUMN
        #######################################################################

        self.telemetry = TelemetryPanel(self.hub)

        self.telemetry.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding,
        )

        dashboard.addWidget(
            self.telemetry,
            28,
        )

        #######################################################################
        # CENTER COLUMN
        #######################################################################

        center_layout = QVBoxLayout()

        center_layout.setSpacing(18)

        ###############################################################
        # Reactor
        ###############################################################

        self.reactor = ReactorWidget()

        self.reactor.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding,
        )

        center_layout.addWidget(
            self.reactor,
            7,
        )

        ###############################################################
        # Timeline
        ###############################################################

        self.timeline = TimelineWidget(self.hub)

        self.timeline.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding,
        )

        center_layout.addWidget(
            self.timeline,
            4,
        )

        dashboard.addLayout(
            center_layout,
            44,
        )

        #######################################################################
        # RIGHT COLUMN
        #######################################################################

        self.ai_panel = AIPanel(self.hub)

        self.ai_panel.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding,
        )

        dashboard.addWidget(
            self.ai_panel,
            28,
        )

        #######################################################################
        # Add Dashboard
        #######################################################################

        root.addLayout(
            dashboard,
            8,
        )

        #######################################################################
        # Developer Console
        #######################################################################

        self.console = DeveloperConsole(self.hub)

        self.console.setMinimumHeight(180)

        self.console.setMaximumHeight(260)

        self.console.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed,
        )

        root.addWidget(
            self.console,
        )

        #######################################################################
        # Dashboard Widgets
        #######################################################################

        self.dashboard_widgets = [

            self.command_bar,

            self.telemetry,

            self.reactor,

            self.timeline,

            self.ai_panel,

            self.console,

        ]


        ###########################################################################
    # Reactor API
    ###########################################################################

    def reactor_widget(self):

        return self.reactor

    ###########################################################################
    # Refresh
    ###########################################################################

    def refresh(self):

        for widget in self.dashboard_widgets:

            if hasattr(widget, "refresh"):

                try:

                    widget.refresh()

                except Exception as error:

                    print(
                        f"[HomeScene] Refresh failed -> "
                        f"{type(widget).__name__}: {error}"
                    )

    ###########################################################################
    # Hub
    ###########################################################################

    def set_hub(self, hub):

        self.hub = hub

        ###############################################################
        # Update Hub References
        ###############################################################

        for widget in self.dashboard_widgets:

            if hasattr(widget, "hub"):

                widget.hub = hub

                #######################################################
                # Connect signals if the widget exposes this helper
                #######################################################

                if hasattr(widget, "_connect_signals"):

                    try:

                        widget._connect_signals()

                    except Exception:

                        pass

        ###############################################################
        # Initial Refresh
        ###############################################################

        self.refresh()

        ###############################################################
        # Startup Logs
        ###############################################################

        if hasattr(self.console, "info"):

            self.console.info("FRIDAY OS V6 Boot Sequence Complete")

            self.console.info("Dashboard Loaded")

            self.console.info("Telemetry Connected")

            self.console.info("Reactor Online")

            self.console.info("AI Core Ready")

        elif hasattr(self.console, "log"):

            self.console.log("FRIDAY OS V6 Boot Sequence Complete")

            self.console.log("Dashboard Loaded")

            self.console.log("Telemetry Connected")

            self.console.log("Reactor Online")

            self.console.log("AI Core Ready")

    ###########################################################################
    # Focus Helpers
    ###########################################################################

    def focus_command_bar(self):

        self.command_bar.setFocus()

    ###########################################################################
    # Keyboard
    ###########################################################################

    def keyPressEvent(self, event):

        ###############################################################
        # Ctrl + K
        ###############################################################

        if (
            event.modifiers() == Qt.ControlModifier
            and event.key() == Qt.Key_K
        ):

            self.focus_command_bar()

            return

        ###############################################################
        # Escape
        ###############################################################

        if event.key() == Qt.Key_Escape:

            self.clearFocus()

            return

        ###############################################################
        # F5 Refresh Dashboard
        ###############################################################

        if event.key() == Qt.Key_F5:

            self.refresh()

            if hasattr(self.console, "info"):

                self.console.info("Dashboard Refreshed")

            return

        super().keyPressEvent(event)
"""
===============================================================================

FRIDAY OS V6

AI Context Panel

Displays FRIDAY's current understanding of the user's activity.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtWidgets import QLabel

from ui.dashboard.widgets.panel import DashboardPanel


class ContextPanel(DashboardPanel):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        hub,

    ):

        self.hub = hub

        super().__init__(

            "AI Context"

        )

        ###############################################################

        self.title_label = QLabel()

        self.app_label = QLabel()

        self.window_label = QLabel()

        self.status_label = QLabel()

        self.ai_label = QLabel()

        ###############################################################

        self._build_panel()

        ###############################################################

        self.hub.data_changed.connect(

            self._hub_changed

        )

        self.refresh()

    ###########################################################################
    # Build
    ###########################################################################

    def _build_panel(self):

        self.title_label.setText(

            "Current Activity"

        )

        self.app_label.setText(

            "Application : ---"

        )

        self.window_label.setText(

            "Window : ---"

        )

        self.status_label.setText(

            "Status : Idle"

        )

        self.ai_label.setText(

            "AI : Waiting..."

        )

        self.add_widget(

            self.title_label

        )

        self.add_widget(

            self.app_label

        )

        self.add_widget(

            self.window_label

        )

        self.add_widget(

            self.status_label

        )

        self.add_widget(

            self.ai_label

        )

    ###########################################################################
    # Hub
    ###########################################################################

    def _hub_changed(

        self,

        key,

    ):

        if key.startswith(

            (

                "window.",

                "activity.",

            )

        ):

            self.refresh()

    ###########################################################################
    # Refresh
    ###########################################################################

    def refresh(self):

        app = self.hub.get(

            "window.app",

            "---",

        )

        title = self.hub.get(

            "window.title",

            "---",

        )

        state = self.hub.get(

            "activity.state",

            "Idle",

        )

        ###############################################################

        self.app_label.setText(

            f"Application : {app}"

        )

        self.window_label.setText(

            f"Window : {title}"

        )

        self.status_label.setText(

            f"Status : {state}"

        )

        ###############################################################

        if app == "---":

            message = "Waiting for activity..."

        else:

            message = f"Monitoring {app}"

        self.ai_label.setText(

            f"AI : {message}"

        )
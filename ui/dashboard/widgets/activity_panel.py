"""
===============================================================================

FRIDAY OS V6

Activity Panel

Displays the user's live activity timeline.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtWidgets import (
    QLabel,
    QListWidget,
    QListWidgetItem,
)

from ui.dashboard.widgets.panel import DashboardPanel


class ActivityPanel(DashboardPanel):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        hub,

    ):

        self.hub = hub

        super().__init__(

            "Activity"

        )

        ###############################################################

        self.current_app = QLabel()

        self.current_window = QLabel()

        self.timeline = QListWidget()

        self.history = []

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

        self.current_app.setText(

            "Application : ---"

        )

        self.current_window.setText(

            "Window : ---"

        )

        self.add_widget(

            self.current_app

        )

        self.add_widget(

            self.current_window

        )

        self.add_widget(

            self.timeline

        )

    ###########################################################################
    # Hub Update
    ###########################################################################

    def _hub_changed(

        self,

        key,

    ):

        if key.startswith(

            "window."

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

        self.current_app.setText(

            f"Application : {app}"

        )

        self.current_window.setText(

            f"Window : {title}"

        )

        ###############################################################

        event = f"{app} — {title}"

        if (

            len(self.history) == 0

            or

            self.history[-1] != event

        ):

            self.history.append(

                event

            )

            self.timeline.addItem(

                QListWidgetItem(

                    event

                )

            )

            self.timeline.scrollToBottom()

            ###########################################################

            if len(self.history) > 100:

                self.history.pop(0)

                self.timeline.takeItem(0)
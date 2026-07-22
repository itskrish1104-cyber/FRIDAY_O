"""
===============================================================================

FRIDAY OS V6

Activity Engine

Transforms monitor data into meaningful activity events.

===============================================================================
"""

from __future__ import annotations

from datetime import datetime

from PySide6.QtCore import QObject, Signal

from core.activity.activity_history import ActivityHistory
from core.activity.event import ActivityEvent


class ActivityEngine(QObject):

    ###########################################################################
    # Signals
    ###########################################################################

    event_created = Signal(object)

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        hub,

    ):

        super().__init__()

        self.hub = hub

        self.history = ActivityHistory()

        ###############################################################
        # Previous State
        ###############################################################

        self.previous_app = ""

        self.previous_window = ""

        self.previous_cpu = None

        self.previous_memory = None

        ###############################################################
        # Listen
        ###############################################################

        self.hub.data_changed.connect(

            self._data_changed

        )

    ###########################################################################
    # Data Changed
    ###########################################################################

    def _data_changed(

        self,

        key,

    ):

        if key.startswith(

            "window."

        ):

            self._window_changed()

        elif key.startswith(

            "system."

        ):

            self._system_changed()

    ###########################################################################
    # Window
    ###########################################################################

    def _window_changed(self):

        app = self.hub.get(

            "window.active_app",

            "",

        )

        title = self.hub.get(

            "window.title",

            "",

        )

        ###############################################################
        # App Changed
        ###############################################################

        if app != self.previous_app:

            self.previous_app = app

            self._add_event(

                category="Application",

                action="Opened",

                source=app,

                title=app,

            )

        ###############################################################
        # Window Changed
        ###############################################################

        if title != self.previous_window:

            self.previous_window = title

            self._add_event(

                category="Window",

                action="Focused",

                source=app,

                title=title,

            )

    ###########################################################################
    # System
    ###########################################################################

    def _system_changed(self):

        cpu = self.hub.get(

            "system.cpu",

            0,

        )

        ram = self.hub.get(

            "system.memory",

            0,

        )

        ###############################################################
        # High CPU
        ###############################################################

        if cpu >= 90:

            if self.previous_cpu != "HIGH":

                self.previous_cpu = "HIGH"

                self._add_event(

                    category="System",

                    action="High CPU Usage",

                    source="CPU",

                    title=f"{cpu}%",

                )

        else:

            self.previous_cpu = None

        ###############################################################
        # High RAM
        ###############################################################

        if ram >= 90:

            if self.previous_memory != "HIGH":

                self.previous_memory = "HIGH"

                self._add_event(

                    category="System",

                    action="High Memory Usage",

                    source="RAM",

                    title=f"{ram}%",

                )

        else:

            self.previous_memory = None

    ###########################################################################
    # Add Event
    ###########################################################################

    def _add_event(

        self,

        category,

        action,

        source,

        title,

    ):

        event = ActivityEvent(

            timestamp=datetime.now(),

            category=category,

            action=action,

            source=source,

            title=title,

        )

        self.history.add(

            event

        )

        self.event_created.emit(

            event

        )

    ###########################################################################
    # History
    ###########################################################################

    def get_history(self):

        return self.history

    ###########################################################################
    # Latest
    ###########################################################################

    def latest(

        self,

        amount=20,

    ):

        return self.history.latest(

            amount

        )

    ###########################################################################
    # Search
    ###########################################################################

    def search(

        self,

        keyword,

    ):

        return self.history.search(

            keyword

        )

    ###########################################################################
    # Clear
    ###########################################################################

    def clear(self):

        self.history.clear()
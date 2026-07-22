"""
===============================================================================

FRIDAY OS

Activity Monitor

Detects the active application.

===============================================================================
"""

from __future__ import annotations

import subprocess

from PySide6.QtCore import QObject, Signal


class ActivityMonitor(QObject):

    ###########################################################################
    # Signals
    ###########################################################################

    updated = Signal(dict)

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.last_app = ""

    ###########################################################################
    # Active App
    ###########################################################################

    def _frontmost_app(self):

        script = """
        tell application "System Events"
            name of first application process whose frontmost is true
        end tell
        """

        try:

            result = subprocess.run(

                ["osascript", "-e", script],

                capture_output=True,

                text=True,

            )

            return result.stdout.strip()

        except Exception:

            return "Unknown"

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        app = self._frontmost_app()

        window = self._frontmost_window()

        data = {

            "active_app": app,
            "active_window": window,

        }

        if app != self.last_app:

            self.last_app = app

            self.updated.emit(data)

        return data
    
        ###########################################################################
    # Frontmost Window
    ###########################################################################

    def _frontmost_window(self):

        script = """
        tell application "System Events"

            tell (first application process whose frontmost is true)

                try

                    return value of attribute "AXTitle" of front window

                on error

                    return ""

                end try

            end tell

        end tell
        """

        try:

            result = subprocess.run(

                ["osascript", "-e", script],

                capture_output=True,

                text=True,

            )

            return result.stdout.strip()

        except Exception:

            return ""
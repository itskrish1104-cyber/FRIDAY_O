"""
===============================================================================

FRIDAY OS V6

Window Worker

Runs active window detection in a background thread.

===============================================================================
"""

from __future__ import annotations

import subprocess

from PySide6.QtCore import QObject
from PySide6.QtCore import Signal


class WindowWorker(QObject):

    updated = Signal(dict)

    ###########################################################################

    def poll(self):

        data = {

            "app": self.active_app(),

            "title": self.window_title(),

        }

        self.updated.emit(data)

    ###########################################################################

    def active_app(self):

        script = '''
        tell application "System Events"
            name of first application process whose frontmost is true
        end tell
        '''

        try:

            return subprocess.check_output(

                [

                    "osascript",

                    "-e",

                    script,

                ],

                text=True,

            ).strip()

        except Exception:

            return ""

    ###########################################################################

    def window_title(self):

        script = '''
        tell application "System Events"

            tell (first application process whose frontmost is true)

                try

                    return name of front window

                on error

                    return ""

                end try

            end tell

        end tell
        '''

        try:

            return subprocess.check_output(

                [

                    "osascript",

                    "-e",

                    script,

                ],

                text=True,

            ).strip()

        except Exception:

            return ""
"""
===============================================================================

FRIDAY OS V6

Window Monitor

Monitors the active application and active window.

===============================================================================
"""

from __future__ import annotations

import subprocess

from PySide6.QtCore import QObject, QTimer

from AppKit import NSWorkspace


class WindowMonitor(QObject):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, hub):

        super().__init__()

        self.hub = hub

        self.timer = QTimer(self)

        self.timer.setInterval(1000)

        self.timer.timeout.connect(

            self.update

        )

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        self.update()

        self.timer.start()

    ###########################################################################
    # Stop
    ###########################################################################

    def stop(self):

        self.timer.stop()

    ###########################################################################
    # Update
    ###########################################################################

    def update(self):

        ###############################################################
        # Active Application
        ###############################################################

        app = NSWorkspace.sharedWorkspace().frontmostApplication()

        app_name = app.localizedName()

        self.hub.set(

            "window.active_app",

            app_name,

        )

        ###############################################################
        # Active Window Title
        ###############################################################

        try:

            script = '''
            tell application "System Events"
                tell (first process whose frontmost is true)
                    return name of front window
                end tell
            end tell
            '''

            title = subprocess.check_output(

                [

                    "osascript",

                    "-e",

                    script,

                ],

                text=True,

            ).strip()

        except Exception:

            title = ""

        self.hub.set(

            "window.title",

            title,

        )
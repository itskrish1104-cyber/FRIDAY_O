"""
===============================================================================

FRIDAY OS

Startup Manager

Handles the complete startup sequence.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import QObject, QTimer


class StartupManager(QObject):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, application):

        super().__init__()

        self.application = application

        self.windows = application.get_windows()

        self.timer = QTimer()

        self.timer.timeout.connect(
            self._next_step
        )

        self.steps = [

            "Loading Settings",

            "Loading Theme",

            "Initializing Services",

            "Initializing Interface",

            "Detecting CPU",

            "Detecting GPU",

            "Detecting Memory",

            "Detecting Storage",

            "Checking Network",

            "Preparing Dashboard",

        ]

        self.current_step = 0

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        print()

        print("=" * 70)

        print("FRIDAY STARTUP")

        print("=" * 70)

        self.windows.show_splash()

        self.timer.start(350)

    ###########################################################################
    # Next Step
    ###########################################################################

    def _next_step(self):

        if self.current_step >= len(self.steps):

            self.timer.stop()

            self.finish()

            return

        text = self.steps[self.current_step]

        print("✓", text)

        if self.windows.splash:

            self.windows.splash.set_status(text)

        self.current_step += 1

    ###########################################################################
    # Finish
    ###########################################################################

    def finish(self):

        print()

        print("Startup Complete.")

        self.windows.hide_splash()

        self.windows.show_main_window()

        print()

        print("=" * 70)

        print("FRIDAY READY")

        print("=" * 70)
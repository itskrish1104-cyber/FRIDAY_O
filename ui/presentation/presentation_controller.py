"""
===============================================================================

FRIDAY OS V6

Presentation Controller

Controls the cinematic startup presentation.

===============================================================================
"""

from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QObject, QTimer

from ui.presentation.presentation_sequence import PRESENTATION_SEQUENCE


class PresentationController(QObject):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self, page):

        super().__init__()

        self.page = page

        self.sequence = PRESENTATION_SEQUENCE

        self.current_index = -1

        self.finished = False

        #######################################################################
        # Timer
        #######################################################################

        self.timer = QTimer()

        self.timer.setInterval(700)

        self.timer.timeout.connect(self._next_step)

        #######################################################################
        # Callback
        #######################################################################

        self.on_finished: Callable[[], None] | None = None

    ###########################################################################
    # Start
    ###########################################################################

    def start(self):

        self.finished = False

        self.current_index = -1

        self.page.reset()

        self.timer.start()

    ###########################################################################
    # Stop
    ###########################################################################

    def stop(self):

        self.timer.stop()

    ###########################################################################
    # Next Step
    ###########################################################################

    def _next_step(self):

        ###############################################################
        # Finished
        ###############################################################

        if self.current_index >= len(self.sequence) - 1:

            self.timer.stop()

            self.finished = True

            self.page.finish()

            if self.on_finished:

                self.on_finished()

            return

        ###############################################################
        # Next Step
        ###############################################################

        self.current_index += 1

        item = self.sequence[self.current_index]

        ###############################################################
        # Update Page
        ###############################################################

        self.page.set_title(

            item["title"]

        )

        self.page.set_description(

            item["description"]

        )

        self.page.set_progress(

            item["progress"]

        )

        self.page.type_line(

            item["title"]

        )

    ###########################################################################
    # Current Step
    ###########################################################################

    def current_step(self):

        if self.current_index < 0:

            return None

        return self.sequence[self.current_index]

    ###########################################################################
    # Complete Current Step
    ###########################################################################

    def complete_current_step(self):

        step = self.current_step()

        if step is None:

            return

        self.page.complete_line(

            step["title"]

        )

    ###########################################################################
    # Restart
    ###########################################################################

    def restart(self):

        self.stop()

        self.start()

    ###########################################################################
    # Finish
    ###########################################################################

    def finish(self):

        self.stop()

        self.finished = True

        self.page.finish()

        if self.on_finished:

            self.on_finished()

    ###########################################################################
    # Skip
    ###########################################################################

    def skip(self):

        self.finish()

    ###########################################################################
    # Progress
    ###########################################################################

    def progress(self):

        if self.current_index < 0:

            return 0

        return self.sequence[self.current_index]["progress"]

    ###########################################################################
    # Total Steps
    ###########################################################################

    def total_steps(self):

        return len(self.sequence)

    ###########################################################################
    # Remaining Steps
    ###########################################################################

    def remaining_steps(self):

        return max(

            0,

            len(self.sequence) - self.current_index - 1,

        )

    ###########################################################################
    # State
    ###########################################################################

    def is_finished(self):

        return self.finished

    ###########################################################################
    # Current Index
    ###########################################################################

    def current_index_value(self):

        return self.current_index
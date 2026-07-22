"""
===============================================================================

FRIDAY OS V6

Typing Label

Animated terminal-style typing label.

===============================================================================
"""

from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QLabel


class TypingLabel(QLabel):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        ###############################################################
        # State
        ###############################################################

        self.full_text = ""

        self.current_index = 0

        self.typing_speed = 25

        self.finished_callback: Callable[[], None] | None = None

        ###############################################################
        # Timer
        ###############################################################

        self.timer = QTimer(self)

        self.timer.timeout.connect(self._next_character)

    ###########################################################################
    # Type Text
    ###########################################################################

    def type_text(
        self,
        text: str,
    ):

        self.timer.stop()

        self.full_text = text

        self.current_index = 0

        self.setText("")

        self.timer.start(self.typing_speed)

    ###########################################################################
    # Next Character
    ###########################################################################

    def _next_character(self):

        if self.current_index >= len(self.full_text):

            self.timer.stop()

            if self.finished_callback is not None:

                self.finished_callback()

            return

        self.current_index += 1

        self.setText(

            self.full_text[: self.current_index]

        )

    ###########################################################################
    # Speed
    ###########################################################################

    def set_speed(
        self,
        milliseconds: int,
    ):

        self.typing_speed = max(1, milliseconds)

    ###########################################################################
    # Callback
    ###########################################################################

    def set_finished_callback(
        self,
        callback: Callable[[], None] | None,
    ):

        self.finished_callback = callback

    ###########################################################################
    # Finish Immediately
    ###########################################################################

    def finish(self):

        self.timer.stop()

        self.current_index = len(self.full_text)

        self.setText(self.full_text)

        if self.finished_callback is not None:

            self.finished_callback()

    ###########################################################################
    # Reset
    ###########################################################################

    def reset(self):

        self.timer.stop()

        self.full_text = ""

        self.current_index = 0

        self.setText("")

    ###########################################################################
    # Clear
    ###########################################################################

    def clear_text(self):

        self.reset()

    ###########################################################################
    # Status
    ###########################################################################

    def is_typing(self):

        return self.timer.isActive()

    ###########################################################################
    # Current Text
    ###########################################################################

    def text_value(self):

        return self.text()

    ###########################################################################
    # Full Text
    ###########################################################################

    def full_text_value(self):

        return self.full_text
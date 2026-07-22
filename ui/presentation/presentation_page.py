"""
===============================================================================

FRIDAY OS V6

Presentation Page

Cinematic startup screen displayed before BootPage.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt

from PySide6.QtWidgets import (
    QLabel,
    QProgressBar,
    QVBoxLayout,
    QWidget,
)

from ui.presentation.typing_label import TypingLabel


class PresentationPage(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        ###############################################################

        self.title = None


        self.subtitle = None

        self.status = None

        self.progress = None

        self.progress_label = None

        ###############################################################

        self._build()

    ###########################################################################
    # Build
    ###########################################################################

    def _build(self):

        layout = QVBoxLayout(self)

        layout.setContentsMargins(

            120,

            80,

            120,

            80,

        )

        layout.setSpacing(24)

        ###############################################################
        # Header
        ###############################################################

        layout.addStretch()

        ###############################################################

        self.title = QLabel(

            "FRIDAY"

        )

        self.title.setAlignment(

            Qt.AlignCenter

        )

        self.title.setObjectName(

            "PresentationTitle"

        )

        ###############################################################

        self.subtitle = QLabel(

            "Artificial Intelligence Operating System"

        )

        self.subtitle.setAlignment(

            Qt.AlignCenter

        )

        self.subtitle.setObjectName(

            "PresentationSubtitle"

        )

        ###############################################################

        layout.addWidget(

            self.title

        )

        layout.addWidget(

            self.subtitle

        )

        ###############################################################

        layout.addSpacing(

            60

        )

        ###############################################################
        # Animated Status
        ###############################################################

        self.status = TypingLabel()

        self.status.setAlignment(

            Qt.AlignLeft

        )

        self.status.setObjectName(

            "PresentationStatus"

        )

        self.status.setWordWrap(

            True

        )

        self.status.set_speed(

            20

        )

        layout.addWidget(

            self.status

        )

        ###############################################################

        layout.addSpacing(

            35

        )

        ###############################################################
        # Progress
        ###############################################################

        self.progress = QProgressBar()

        self.progress.setRange(

            0,

            100,

        )

        self.progress.setValue(0)

        self.progress.setTextVisible(

            False

        )

        self.progress.setFixedHeight(

            4

        )

        layout.addWidget(

            self.progress

        )

        ###############################################################

        self.progress_label = QLabel(

            "0%"

        )

        self.progress_label.setAlignment(

            Qt.AlignCenter

        )

        layout.addWidget(

            self.progress_label

        )

        ###############################################################

        layout.addStretch()

    ###########################################################################
    # Title
    ###########################################################################

    def set_title(
        self,
        text: str,
    ):

        self.title.setText(text)

    ###########################################################################
    # Description
    ###########################################################################

    def set_description(
        self,
        text: str,
    ):

        self.subtitle.setText(text)

    ###########################################################################
    # Progress
    ###########################################################################

    def set_progress(
        self,
        value: int,
    ):

        value = max(0, min(100, value))

        self.progress.setValue(value)

        self.progress_label.setText(f"{value}%")

    ###########################################################################
    # Typing
    ###########################################################################

    def type_line(
        self,
        text: str,
    ):

        self.status.type_text(f"> {text}...")

    ###########################################################################
    # Complete
    ###########################################################################

    def complete_line(
        self,
        text: str,
    ):

        self.status.finish()

        self.status.setText(f"✓ {text}")

    ###########################################################################
    # Reset
    ###########################################################################

    def reset(self):

        self.title.setText(
            "FRIDAY"
        )

        self.subtitle.setText(
            "Artificial Intelligence Operating System"
        )

        self.progress.setValue(0)

        self.progress_label.setText("0%")

        self.status.reset()

        self.status.setText(
            "Starting..."
        )

    ###########################################################################
    # Finish
    ###########################################################################

    def finish(self):

        self.progress.setValue(100)

        self.progress_label.setText("100%")

        self.status.finish()

        self.status.setText(
            "Launching FRIDAY..."
        )

    ###########################################################################
    # Widgets
    ###########################################################################

    def title_widget(self):

        return self.title

    ###########################################################################

    def subtitle_widget(self):

        return self.subtitle

    ###########################################################################

    def status_widget(self):

        return self.status

    ###########################################################################

    def progress_widget(self):

        return self.progress

    ###########################################################################

    def progress_label_widget(self):

        return self.progress_label

    ###########################################################################
    # State
    ###########################################################################

    def current_progress(self):

        return self.progress.value()

    ###########################################################################

    def current_status(self):

        return self.status.text_value()

    ###########################################################################
    # Show
    ###########################################################################

    def showEvent(
        self,
        event,
    ):

        super().showEvent(event)

    ###########################################################################
    # Resize
    ###########################################################################

    def resizeEvent(
        self,
        event,
    ):

        super().resizeEvent(event)
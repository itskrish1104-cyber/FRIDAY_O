"""
===============================================================================

FRIDAY OS V6

Boot Page

The first screen shown during startup.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QTextEdit,
    QHBoxLayout,
    QVBoxLayout,
    QFrame,
)

from ui.reactor.reactor_widget import ReactorWidget


class BootPage(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.reactor = None

        self.boot_log = None

        self.status_panel = None

        self.progress_label = None

        self.title = None

        self.subtitle = None

        self._build()

    ###########################################################################
    # Build
    ###########################################################################

    def _build(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(

            40,

            40,

            40,

            40,

        )

        root.setSpacing(30)

        ###############################################################
        # Header
        ###############################################################

        self.title = QLabel(

            "FRIDAY OS V6"

        )

        self.title.setAlignment(

            Qt.AlignCenter

        )

        ###############################################################

        self.subtitle = QLabel(

            "Artificial Intelligence"

        )

        self.subtitle.setAlignment(

            Qt.AlignCenter

        )

        ###############################################################

        root.addWidget(

            self.title

        )

        root.addWidget(

            self.subtitle

        )

        ###############################################################
        # Reactor
        ###############################################################

        self.reactor = ReactorWidget()

        root.addWidget(

            self.reactor,

            4,

        )

        ###############################################################
        # Bottom
        ###############################################################

        bottom = QHBoxLayout()

        bottom.setSpacing(25)

        ###############################################################
        # Boot Log
        ###############################################################

        log_frame = QFrame()

        log_layout = QVBoxLayout(

            log_frame

        )

        log_title = QLabel(

            "BOOT LOG"

        )

        self.boot_log = QTextEdit()

        self.boot_log.setReadOnly(True)

        log_layout.addWidget(

            log_title

        )

        log_layout.addWidget(

            self.boot_log

        )

        ###############################################################
        # System
        ###############################################################

        system_frame = QFrame()

        system_layout = QVBoxLayout(

            system_frame

        )

        system_title = QLabel(

            "SYSTEM"

        )

        self.status_panel = QTextEdit()

        self.status_panel.setReadOnly(True)

        system_layout.addWidget(

            system_title

        )

        system_layout.addWidget(

            self.status_panel

        )

        ###############################################################

        bottom.addWidget(

            log_frame,

            2,

        )

        bottom.addWidget(

            system_frame,

            1,

        )

        ###############################################################

        root.addLayout(

            bottom,

            2,

        )

        ###############################################################
        # Footer
        ###############################################################

        self.progress_label = QLabel(

            "Preparing your workspace..."

        )

        self.progress_label.setAlignment(

            Qt.AlignCenter

        )

        root.addWidget(

            self.progress_label

        )

    ###########################################################################
    # Boot Log
    ###########################################################################

    def append_log(

        self,

        text: str,

    ):

        """
        Append a boot message.
        """

        self.boot_log.append(text)

        scrollbar = self.boot_log.verticalScrollBar()

        scrollbar.setValue(

            scrollbar.maximum()

        )

    ###########################################################################
    # Clear Log
    ###########################################################################

    def clear_log(self):

        """
        Clear the boot log.
        """

        self.boot_log.clear()

    ###########################################################################
    # Status
    ###########################################################################

    def set_status(

        self,

        text: str,

    ):

        """
        Update footer status.
        """

        self.progress_label.setText(

            text

        )

    ###########################################################################
    # System Information
    ###########################################################################

    def update_system_info(

        self,

        cpu: float = 0,

        ram: float = 0,

        fps: int = 60,

        python: str = "",

        qt: str = "",

    ):

        """
        Update the system panel.
        """

        if not python:

            import platform

            python = platform.python_version()

        if not qt:

            from PySide6 import __version__

            qt = __version__

        text = f"""
CPU

{cpu:.1f} %

RAM

{ram:.1f} %

FPS

{fps}

Python

{python}

Qt

{qt}

Renderer

OpenGL

AI

OFFLINE
"""

        self.status_panel.setPlainText(

            text.strip()

        )

    ###########################################################################
    # Progress
    ###########################################################################

    def set_progress(

        self,

        task: str,

        percent: int,

    ):

        """
        Update current boot progress.
        """

        self.progress_label.setText(

            f"{task} ({percent}%)"

        )

    ###########################################################################
    # Startup
    ###########################################################################

    def initialize(self):

        """
        Prepare the boot page.
        """

        self.clear_log()

        self.update_system_info()

        self.set_status(

            "Preparing your workspace..."

        )

    ###########################################################################
    # Complete
    ###########################################################################

    def complete(self):

        """
        Called when boot has completed.
        """

        self.append_log("")

        self.append_log("✓ All systems online")

        self.set_status(

            "Welcome to FRIDAY."

        )

    ###########################################################################
    # API
    ###########################################################################

    def reactor_widget(self):

        return self.reactor

    ###########################################################################
    # API
    ###########################################################################

    def log_widget(self):

        return self.boot_log

    ###########################################################################
    # API
    ###########################################################################

    def status_widget(self):

        return self.status_panel
    
    ###########################################################################
    # Animation
    ###########################################################################

    def start_boot(self):
        """
        Called before BootManager begins.
        """

        self.initialize()

        self.append_log("")

        self.append_log("FRIDAY OS V6")

        self.append_log("----------------------------------------")

        self.append_log("Boot sequence started.")

    ###########################################################################
    # Task Started
    ###########################################################################

    def task_started(

        self,

        task: str,

    ):

        self.set_status(task)

        self.append_log(

            f"> {task}"

        )

    ###########################################################################
    # Task Finished
    ###########################################################################

    def task_finished(

        self,

        task: str,

        percent: int,

    ):

        self.set_progress(

            task,

            percent,

        )

        self.append_log(

            f"✓ {task}"

        )

    ###########################################################################
    # Task Failed
    ###########################################################################

    def task_failed(

        self,

        task: str,

        error: str,

    ):

        self.append_log("")

        self.append_log(

            f"✗ {task}"

        )

        self.append_log(error)

        self.set_status(

            "Startup Failed"

        )

    ###########################################################################
    # Boot Complete
    ###########################################################################

    def boot_complete(self):

        self.append_log("")

        self.append_log(

            "✓ All Systems Online"

        )

        self.append_log(

            "Launching Workspace..."

        )

        self.set_status(

            "Welcome Back."

        )

    ###########################################################################
    # Reset
    ###########################################################################

    def reset(self):

        self.clear_log()

        self.initialize()

    ###########################################################################
    # Paint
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
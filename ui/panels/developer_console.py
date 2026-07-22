"""
===============================================================================

FRIDAY OS V6

Developer Console

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum, auto

from PySide6.QtCore import (
    Qt,
    QTimer,
)

from PySide6.QtGui import (
    QColor,
    QTextCursor,
    QFont,
)

from PySide6.QtWidgets import (
    QLabel,
    QTextEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)

from ui.widgets.base_widget import BaseWidget


###############################################################################
# LOG LEVEL
###############################################################################

class LogLevel(Enum):

    INFO = auto()

    SUCCESS = auto()

    WARNING = auto()

    ERROR = auto()

    DEBUG = auto()


###############################################################################
# MODEL
###############################################################################

@dataclass
class ConsoleMessage:

    timestamp: str
    level: LogLevel
    text: str


###############################################################################
# DEVELOPER CONSOLE
###############################################################################

class DeveloperConsole(BaseWidget):

    MAX_LINES = 500

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        hub=None,

        parent=None,

    ):

        self.hub = hub

        self.messages = []

        self.cursor_visible = True

        super().__init__(parent)

        if self.hub:

            self.hub.data_changed.connect(
                self._hub_changed
            )

        self.cursor_timer = QTimer(self)

        self.cursor_timer.timeout.connect(
            self._cursor_animation
        )

        self.cursor_timer.start(500)

    ###########################################################################
    # Initialize
    ###########################################################################

    def initialize(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(
            10,
            10,
            10,
            10,
        )

        root.setSpacing(8)

        #######################################################################
        # Header
        #######################################################################

        header = QHBoxLayout()

        self.title = QLabel(
            "DEVELOPER CONSOLE"
        )

        self.title.setStyleSheet("""

        QLabel{

            color:#00F5FF;

            font-size:12pt;

            font-weight:bold;

            background:transparent;

        }

        """)

        header.addWidget(self.title)

        header.addStretch()

        self.clear_button = QPushButton(
            "CLEAR"
        )

        self.clear_button.setCursor(
            Qt.PointingHandCursor
        )

        self.clear_button.setStyleSheet("""

        QPushButton{

            background:#101722;

            color:#00F5FF;

            border:1px solid #00F5FF;

            border-radius:8px;

            padding:6px 14px;

        }

        QPushButton:hover{

            background:#162235;

        }

        """)

        header.addWidget(
            self.clear_button
        )

        root.addLayout(header)

        #######################################################################
        # Terminal
        #######################################################################

        self.console = QTextEdit()

        self.console.setReadOnly(True)

        self.console.setFont(

            QFont(

                "Consolas",

                10,

            )

        )

        self.console.setStyleSheet("""

        QTextEdit{

            background:#090C12;

            color:#00FF99;

            border:2px solid #00F5FF;

            border-radius:12px;

            padding:10px;

        }

        """)

        root.addWidget(self.console)

        #######################################################################
        # Prompt
        #######################################################################

        self.prompt = QLabel(
            "FRIDAY > █"
        )

        self.prompt.setStyleSheet("""

        QLabel{

            color:#00FF99;

            font-family:Consolas;

            font-size:11pt;

            background:transparent;

        }

        """)

        root.addWidget(self.prompt)

        #######################################################################
        # Signals
        #######################################################################

        self.clear_button.clicked.connect(
            self.clear
        )


    ###########################################################################
    # Cursor Animation
    ###########################################################################

    def _cursor_animation(self):

        self.cursor_visible = not self.cursor_visible

        if self.cursor_visible:

            self.prompt.setText(
                "FRIDAY > █"
            )

        else:

            self.prompt.setText(
                "FRIDAY > "
            )

    ###########################################################################
    # Hub Updates
    ###########################################################################

    def _hub_changed(self, key):

        if self.hub is None:

            return

        interesting = (

            "system.",
            "battery.",
            "network.",
            "window.",
            "voice.",
            "ai.",

        )

        if not key.startswith(interesting):

            return

        value = self.hub.get(key)

        self.info(
            f"{key} = {value}"
        )

    ###########################################################################
    # Color
    ###########################################################################

    def _level_color(

        self,

        level,

    ):

        if level == LogLevel.INFO:

            return "#00F5FF"

        if level == LogLevel.SUCCESS:

            return "#00FF88"

        if level == LogLevel.WARNING:

            return "#FFD000"

        if level == LogLevel.ERROR:

            return "#FF4444"

        if level == LogLevel.DEBUG:

            return "#AAAAAA"

        return "#FFFFFF"

    ###########################################################################
    # Log
    ###########################################################################

    def log(

        self,

        level,

        message,

    ):

        timestamp = datetime.now().strftime(

            "%H:%M:%S"

        )

        color = self._level_color(
            level
        )

        html = f"""
<span style="color:#7F8FA6;">[{timestamp}]</span>
<span style="color:{color};">[{level.name}]</span>
<span style="color:white;"> {message}</span>
"""

        self.console.append(
            html
        )

        cursor = self.console.textCursor()

        cursor.movePosition(
            QTextCursor.End
        )

        self.console.setTextCursor(
            cursor
        )

        self.messages.append(

            ConsoleMessage(

                timestamp=timestamp,

                level=level,

                text=message,

            )

        )

        while len(self.messages) > self.MAX_LINES:

            self.messages.pop(0)


            ###########################################################################
    # Helpers
    ###########################################################################

    def info(

        self,

        message,

    ):

        self.log(

            LogLevel.INFO,

            message,

        )


    def success(

        self,

        message,

    ):

        self.log(

            LogLevel.SUCCESS,

            message,

        )


    def warning(

        self,

        message,

    ):

        self.log(

            LogLevel.WARNING,

            message,

        )


    def error(

        self,

        message,

    ):

        self.log(

            LogLevel.ERROR,

            message,

        )


    def debug(

        self,

        message,

    ):

        self.log(

            LogLevel.DEBUG,

            message,

        )

            ###########################################################################
    # Clear
    ###########################################################################

    def clear(self):

           self.console.clear()

           self.messages.clear()
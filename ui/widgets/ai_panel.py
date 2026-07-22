"""
===============================================================================

FRIDAY OS V6

AI Command Center

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto

from PySide6.QtCore import (
    Qt,
    QTimer,
    QPropertyAnimation,
    QEasingCurve,
)

from PySide6.QtGui import (
    QColor,
    QFont,
    QPainter,
    QLinearGradient,
    QPen,
)

from PySide6.QtWidgets import (
    QLabel,
    QWidget,
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QSizePolicy,
)

from ui.widgets.base_widget import BaseWidget


###############################################################################
# AI STATES
###############################################################################

class AIState(Enum):

    IDLE = auto()

    LISTENING = auto()

    THINKING = auto()

    SPEAKING = auto()

    EXECUTING = auto()

    OFFLINE = auto()


###############################################################################
# AI DATA
###############################################################################

@dataclass
class AIInformation:

    state: AIState = AIState.IDLE

    mode: str = "Ready"

    task: str = "Waiting"

    confidence: str = "--"

    suggestion: str = "None"

    voice: str = "Ready"


###############################################################################
# STATUS CARD
###############################################################################

class AIStatusCard(QFrame):

    def __init__(self, title, value="", parent=None):

        super().__init__(parent)

        self.setMinimumHeight(82)

        self.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Fixed,

        )

        self.title = QLabel(title)

        self.value = QLabel(value)

        self.title.setFont(

            QFont("Segoe UI",9,QFont.Bold)

        )

        self.value.setFont(

            QFont("Segoe UI",18,QFont.Bold)

        )

        self.title.setStyleSheet(

            "color:#9EB6C8;background:transparent;"

        )

        self.value.setStyleSheet(

            "color:#00F5FF;background:transparent;"

        )

        layout = QVBoxLayout(self)

        layout.setContentsMargins(14,12,14,12)

        layout.setSpacing(4)

        layout.addWidget(self.title)

        layout.addWidget(self.value)

        self.animation = QPropertyAnimation(

            self,

            b"windowOpacity",

        )

        self.animation.setDuration(250)

        self.animation.setStartValue(.7)

        self.animation.setEndValue(1)

        self.animation.setEasingCurve(

            QEasingCurve.OutCubic

        )
###############################################################################
# AI CORE
###############################################################################

class AICore(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.radius = 55

        self.phase = 0

        self.color = QColor(0,245,255)

        self.setMinimumHeight(150)

        self.timer = QTimer(self)

        self.timer.timeout.connect(self.animate)

        self.timer.start(16)

    ###########################################################################

    def animate(self):

        self.phase += 0.05

        self.update()

    ###########################################################################

    def setColor(self, color):

        self.color = QColor(color)

    ###########################################################################

    def paintEvent(self, event):

        import math

        painter = QPainter(self)

        painter.setRenderHint(QPainter.Antialiasing)

        center = self.rect().center()

        ##########################################################

        for i in range(5):

            alpha = 70 - i * 12

            r = self.radius + i * 10 + math.sin(self.phase+i)*2

            c = QColor(self.color)

            c.setAlpha(alpha)

            painter.setPen(QPen(c,2))

            painter.drawEllipse(center,r,r)

        ##########################################################

        gradient = QLinearGradient(

            center.x(),

            center.y()-60,

            center.x(),

            center.y()+60,

        )

        gradient.setColorAt(

            0,

            QColor(0,255,255),

        )

        gradient.setColorAt(

            1,

            QColor(0,90,255),

        )

        painter.setBrush(gradient)

        painter.setPen(Qt.NoPen)

        painter.drawEllipse(

            center,

            35,

            35,

        )






class AIPanel(BaseWidget):

    def __init__(

        self,

        hub=None,

        parent=None,

    ):

        self.hub = hub

        self.info = AIInformation()

        super().__init__(parent)

        if self.hub is not None:

            self.hub.data_changed.connect(

                self._hub_changed

            )

            self.refresh()

        ##########################################################

        self.pulse = False

        self.timer = QTimer(self)

        self.timer.timeout.connect(

            self._pulse

        )

        self.timer.start(600)

    ###############################################################################
# Initialize
###############################################################################

    def initialize(self):

     root = QVBoxLayout(self)

     root.setContentsMargins(16, 16, 16, 16)

     root.setSpacing(12)

    ###########################################################################
    # HEADER
    ###########################################################################

     self.header = QLabel("FRIDAY AI")

     self.header.setAlignment(Qt.AlignCenter)

     self.header.setFont(

        QFont(

            "Segoe UI",

            12,

            QFont.Bold,

        )

    )

     self.header.setStyleSheet("""

        QLabel{

            color:#00F5FF;

            background:transparent;

            letter-spacing:1px;

        }

    """)

     root.addWidget(self.header)



###########################################################################
# DECISIONS
###########################################################################

     title = QLabel("RECENT DECISIONS")

     title.setStyleSheet("""

QLabel{

    color:#7FDFFF;

    font-weight:bold;

    background:transparent;

}

""")

     root.addWidget(title)

     self.decisions = QLabel(

"No recent decisions."

)

     self.decisions.setWordWrap(True)

     self.decisions.setStyleSheet("""

QLabel{

    color:#CFE8FF;

    background:transparent;

}

""")

     root.addWidget(self.decisions)

    ###########################################################################
# AI CORE
###########################################################################

     self.core = AICore()

     root.addWidget(

    self.core,

    alignment=Qt.AlignCenter,

)

    ###########################################################################
    # AI STATUS INDICATOR
    ###########################################################################

     indicator_layout = QHBoxLayout()

     indicator_layout.setSpacing(10)

     self.status_dot = QLabel("●")

     self.status_dot.setFont(

        QFont(

            "Segoe UI",

            20,

        )

    )

     self.status_dot.setStyleSheet(

        "color:#00F5FF;background:transparent;"

    )

     self.status_text = QLabel("IDLE")

     self.status_text.setFont(

        QFont(

            "Segoe UI",

            11,

            QFont.Bold,

        )

    )

     self.status_text.setStyleSheet(

        "color:white;background:transparent;"

    )

     indicator_layout.addStretch()

     indicator_layout.addWidget(self.status_dot)

     indicator_layout.addWidget(self.status_text)

     indicator_layout.addStretch()

     root.addLayout(indicator_layout)

    ###########################################################################
    # STATUS CARDS
    ###########################################################################

     self.mode_card = AIStatusCard(

        "MODE",

        "Ready",

    )

     self.task_card = AIStatusCard(

        "TASK",

        "Waiting",

    )

     self.confidence_card = AIStatusCard(

        "CONFIDENCE",

        "--",

    )

     self.voice_card = AIStatusCard(

        "VOICE",

        "Ready",

    )

     self.cards = [

        self.mode_card,

        self.task_card,

        self.confidence_card,

        self.voice_card,

    ]

     for card in self.cards:

        root.addWidget(card)

    ###########################################################################
    # CURRENT OBJECTIVE
    ###########################################################################

     self.objective_title = QLabel(

        "CURRENT OBJECTIVE"

    )

     self.objective_title.setStyleSheet("""

        QLabel{

            color:#7FCFFF;

            font-weight:bold;

            background:transparent;

        }

    """)

     root.addWidget(self.objective_title)

     self.objective = QLabel(

        "Waiting for command..."

    )

     self.objective.setWordWrap(True)

     self.objective.setStyleSheet("""

        QLabel{

            color:white;

            background:transparent;

        }

    """)

     root.addWidget(self.objective)

    ###########################################################################
    # AI SUGGESTION
    ###########################################################################

     self.suggestion_title = QLabel(

        "SUGGESTION"

    )

     self.suggestion_title.setStyleSheet("""

        QLabel{

            color:#7FCFFF;

            font-weight:bold;

            background:transparent;

        }

    """)

     root.addWidget(self.suggestion_title)

     self.suggestion = QLabel(

        "No suggestions."

    )

     self.suggestion.setWordWrap(True)

     self.suggestion.setStyleSheet("""

        QLabel{

            color:#BFD8E8;

            background:transparent;

        }

    """)

     root.addWidget(self.suggestion)

     root.addStretch()


    ###########################################################################
# ACTIVE TOOLS
###########################################################################

     title = QLabel("ACTIVE TOOLS")

     title.setStyleSheet("""

      QLabel{

    color:#7FDFFF;

    font-weight:bold;

    background:transparent;

}

""")

     root.addWidget(title)

     self.tools = QLabel(

"""• Vision

• Memory

• Automation

• Voice"""

)

     self.tools.setStyleSheet("""

       QLabel{

    color:white;

    background:transparent;

}

""")

     root.addWidget(self.tools)

    ###############################################################################
# Pulse Animation
###############################################################################

    def _pulse(self):

     state = self.info.state

     if state == AIState.IDLE:

      color = "#00F5FF"

     elif state == AIState.LISTENING:

      color = "#00FF99"

     elif state == AIState.THINKING:

      color = "#FFD000"

     elif state == AIState.SPEAKING:

      color = "#00AAFF"

     elif state == AIState.EXECUTING:

      color = "#FF8800"

     else:

      color = "#777777"

     alpha = "FF" if self.pulse else "88"

     self.status_dot.setStyleSheet(

        f"""

        QLabel{{

            color:{color}{alpha};

            background:transparent;

        }}

        """

    )

    ###############################################################################
# Hub Updates
###############################################################################

    def _hub_changed(self, key):

     if key.startswith(("ai.", "voice.")):

        self.refresh()


###############################################################################
# Card Helper
###############################################################################

    def _set_card(

    self,

    card,

    value,

):

     if card.value.text() == str(value):

        return

     card.value.setText(str(value))

     card.animation.stop()

     card.animation.start()


###############################################################################
# State Helper
###############################################################################

    def _state_from_text(

    self,

    text,

):

     text = str(text).lower()

     if "listen" in text:

        return AIState.LISTENING

     if "think" in text:

        return AIState.THINKING

     if "speak" in text:

        return AIState.SPEAKING

     if "execut" in text:

        return AIState.EXECUTING

     if "offline" in text:

        return AIState.OFFLINE

     return AIState.IDLE


###############################################################################
# Refresh
###############################################################################

    def refresh(self):

     if self.hub is None:

        return

    ##############################################################
    # Hub Values
    ##############################################################

     status = self.hub.get(

        "ai.status",

        "Idle",

    )

     mode = self.hub.get(

        "ai.mode",

        "Ready",

    )

     task = self.hub.get(

        "ai.task",

        "Waiting",

    )

     confidence = self.hub.get(

        "ai.confidence",

        "--",

    )

     suggestion = self.hub.get(

        "ai.suggestion",

        "None",

    )

     voice = self.hub.get(

        "voice.status",

        "Ready",

    )

    ##############################################################
    # Internal State
    ##############################################################

     self.info.state = self._state_from_text(

        status

    )

     self.info.mode = mode

     self.info.task = task

     self.info.confidence = confidence

     self.info.suggestion = suggestion

     self.info.voice = voice

    ##############################################################
    # Header
    ##############################################################

     self.status_text.setText(

        status.upper()

    )

    ##############################################################
    # Cards
    ##############################################################

     self._set_card(

        self.mode_card,

        mode,

    )

     self._set_card(

        self.task_card,

        task,

    )

     self._set_card(

        self.confidence_card,

        confidence,

    )

     self._set_card(

        self.voice_card,

        voice,

    )

    ##############################################################
    # Objective
    ##############################################################

     if self.info.state == AIState.IDLE:

        objective = "Awaiting your next command."

     elif self.info.state == AIState.LISTENING:

        objective = "Listening for voice input."

     elif self.info.state == AIState.THINKING:

        objective = "Analyzing information and planning."

     elif self.info.state == AIState.SPEAKING:

        objective = "Generating spoken response."

     elif self.info.state == AIState.EXECUTING:

        objective = "Executing requested operation."

     else:
 
        objective = "AI subsystem offline."

     self.objective.setText(

        objective

    )

    ##############################################################
    # Suggestion
    ##############################################################

     self.suggestion.setText(

        suggestion

    )
     

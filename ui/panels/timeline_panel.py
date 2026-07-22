"""
===============================================================================

FRIDAY OS V6

Activity Timeline

===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum, auto

from PySide6.QtCore import (
    Qt,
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
    QWidget,
    QLabel,
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QSizePolicy,
    QScrollArea,
)

from ui.widgets.base_widget import BaseWidget
from PySide6.QtCore import QTimer


###############################################################################
# EVENT TYPES
###############################################################################

class EventType(Enum):

    SYSTEM = auto()

    AI = auto()

    VOICE = auto()

    WARNING = auto()

    SUCCESS = auto()


###############################################################################
# EVENT MODEL
###############################################################################

@dataclass
class TimelineEvent:

    time: str

    icon: str

    title: str

    description: str

    type: EventType

    ###############################################################################
# EVENT CARD
###############################################################################

class EventCard(QFrame):

    def __init__(

        self,

        event,

        parent=None,

    ):

        super().__init__(parent)

        self.event = event

        self.setMinimumHeight(92)

        self.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Fixed,

        )

        ###############################################################

        self.icon = QLabel(event.icon)

        self.time = QLabel(event.time)

        self.title = QLabel(event.title)

        self.description = QLabel(event.description)

        ###############################################################

        self.icon.setFont(

            QFont("Segoe UI Emoji",18)

        )

        self.time.setFont(

            QFont("Consolas",9)

        )

        self.title.setFont(

            QFont("Segoe UI",10,QFont.Bold)

        )

        self.description.setWordWrap(True)

        ###############################################################

        self.time.setStyleSheet(

            "color:#7FA8C2;background:transparent;"

        )

        self.title.setStyleSheet(

            "color:white;background:transparent;"

        )

        self.description.setStyleSheet(

            "color:#BCD2E3;background:transparent;"

        )

        ###############################################################

        left = QVBoxLayout()

        left.addWidget(self.icon)

        left.addStretch()

        ###############################################################

        right = QVBoxLayout()

        right.addWidget(self.time)

        right.addWidget(self.title)

        right.addWidget(self.description)

        ###############################################################

        layout = QHBoxLayout(self)

        layout.setContentsMargins(

            14,

            12,

            14,

            12,

        )

        layout.setSpacing(12)

        layout.addLayout(left)

        layout.addLayout(right)

        ###############################################################

        self.animation = QPropertyAnimation(

            self,

            b"windowOpacity",

        )

        self.animation.setDuration(250)

        self.animation.setStartValue(.65)

        self.animation.setEndValue(1)

        self.animation.setEasingCurve(

            QEasingCurve.OutCubic

        )
        ##############################################################

        self.live_state = True
        self.timer = QTimer(self)

        self.timer.timeout.connect(

        self._blink

)

        self.timer.start(700)

        ###########################################################################
    # Paint
    ###########################################################################

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(QPainter.Antialiasing)

        rect = self.rect().adjusted(2,2,-2,-2)

    ####################################################################
    # Background
    ####################################################################

        gradient = QLinearGradient(

        0,

        0,

        0,

        rect.height(),

    )

        gradient.setColorAt(

        0,

        QColor(24,32,48,245),

    )

        gradient.setColorAt(

        1,

        QColor(10,14,24,245),

    )

        painter.setPen(Qt.NoPen)

        painter.setBrush(gradient)

        painter.drawRoundedRect(

        rect,

        18,

        18,

    )
     
        ###############################################################

        if self.event.type == EventType.AI:

         color = QColor(0,245,255)

        elif self.event.type == EventType.VOICE:

         color = QColor(0,255,160)

        elif self.event.type == EventType.WARNING:

         color = QColor(255,180,0)

        elif self.event.type == EventType.SUCCESS:

         color = QColor(80,255,120)

        else:

         color = QColor(140,170,255)


        pen = QPen(

        color,

        2,

    )

        painter.setPen(pen)

        painter.setBrush(Qt.NoBrush)

        painter.drawRoundedRect(

        rect,

        18,

        18,

    )
        

        pen = QPen(

        color,

        3,

    )

        painter.setPen(pen)

        painter.drawLine(

        34,

        0,

        34,

        rect.height(),

    )
        

        painter.setBrush(color)

        painter.setPen(Qt.NoPen)

        painter.drawEllipse(

        26,

        rect.center().y()-8,

        16,

        16,

    )
        

        pen = QPen(

         color,

        2,

    )

        painter.setPen(pen)

        s = 12

        painter.drawLine(10,10,10+s,10)

        painter.drawLine(10,10,10,10+s)

        painter.drawLine(rect.right()-10,10,rect.right()-10-s,10)

        painter.drawLine(rect.right()-10,10,rect.right()-10,10+s)

        painter.drawLine(10,rect.bottom()-10,10+s,rect.bottom()-10)

        painter.drawLine(10,rect.bottom()-10,10,rect.bottom()-10-s)

        painter.drawLine(rect.right()-10,rect.bottom()-10,

                     rect.right()-10-s,

                     rect.bottom()-10)

        painter.drawLine(rect.right()-10,

                     rect.bottom()-10,

                     rect.right()-10,

                     rect.bottom()-10-s)

        super().paintEvent(event)


###############################################################################
# TIMELINE
###############################################################################

class TimelineWidget(BaseWidget):

    MAX_EVENTS = 150

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(

        self,

        hub=None,

        parent=None,

    ):

        self.hub = hub

        self.events = []

        self.cards = []

        self._last_values = {}

        super().__init__(parent)

        if self.hub is not None:

            self.hub.data_changed.connect(

                self._hub_changed

            )
    ###############################################################################
# Initialize
###############################################################################

    def initialize(self):

     root = QVBoxLayout(self)

     root.setContentsMargins(

        12,

        12,

        12,

        12,

    )

     root.setSpacing(12)

    ###########################################################################
    # HEADER
    ###########################################################################

     self.header = QLabel(

        "ACTIVITY TIMELINE"

    )

     self.header.setAlignment(

        Qt.AlignCenter

    )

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

     root.addWidget(

        self.header

    )

    ###########################################################################
    # LIVE STATUS
    ###########################################################################

     self.live = QLabel(

        "● LIVE"

    )

     self.live.setAlignment(

        Qt.AlignCenter

    )

     self.live.setStyleSheet("""

    QLabel{

        color:#00FFAA;

        background:transparent;

        font-weight:bold;

    }

    """)

     root.addWidget(

        self.live

    )

    ###########################################################################
    # SCROLL AREA
    ###########################################################################

     self.scroll = QScrollArea()

     self.scroll.setWidgetResizable(True)

     self.scroll.setFrameShape(

        QFrame.NoFrame

    )

     self.container = QWidget()

     self.layout = QVBoxLayout(

        self.container

    )

     self.layout.setSpacing(10)

     self.layout.addStretch()

     self.scroll.setWidget(

        self.container

    )

     root.addWidget(

        self.scroll

    )
     
    ###############################################################################
# Icons
###############################################################################

    def _icon(self, event_type):

     if event_type == EventType.AI:

        return "🤖"

     if event_type == EventType.SYSTEM:

        return "🖥"

     if event_type == EventType.VOICE:

        return "🎤"

     if event_type == EventType.WARNING:

        return "⚠"

     if event_type == EventType.SUCCESS:

        return "✅"

     return "•"
     

    ###############################################################################
# Add Event
###############################################################################

    def add_event(

    self,

    title,

    description,

    event_type,

):

     timestamp = datetime.now().strftime(

        "%H:%M:%S"

    )

     event = TimelineEvent(

        time=timestamp,

        icon=self._icon(event_type),

        title=title,

        description=description,

        type=event_type,

    )

     card = EventCard(

        event

    )

     self.cards.insert(

        0,

        card,

    )

     self.layout.insertWidget(

        0,

        card,

    )

     card.animation.start()

    ##########################################################

     while len(self.cards) > self.MAX_EVENTS:

        old = self.cards.pop()

        old.deleteLater()


    ###############################################################################
# Hub Updates
###############################################################################

    def _hub_changed(self, key):

     interesting = (

        "window.",

        "system.",

        "battery.",

        "network.",

        "voice.",

        "ai.",

    )

     if not key.startswith(interesting):

        return

     value = self.hub.get(key)

    ############################################################

     if self._last_values.get(key) == value:

        return

     self._last_values[key] = value

    ############################################################

     self._create_event(

        key,

        value,

    )
     
    ###############################################################################
# Event Classifier
###############################################################################

    def _create_event(

    self,

    key,

    value,

):

    ###############################################################
    # AI
    ###############################################################

        if key.startswith("ai."):

         self.add_event(

            "AI UPDATE",

            f"{key} → {value}",

            EventType.AI,

        )

         return

    ###############################################################
    # Voice
    ###############################################################

        if key.startswith("voice."):

         self.add_event(

            "VOICE EVENT",

            str(value),

            EventType.VOICE,

        )

         return

    ###############################################################
    # Battery
    ###############################################################

        if key.startswith("battery."):

            title = "BATTERY"

            event = EventType.SYSTEM

            try:

             if float(value) < 20:

                event = EventType.WARNING

            except Exception:

             pass

            self.add_event(

            title,

            f"{key} : {value}",

            event,

        )

            return

    ###############################################################
    # Network
    ###############################################################

        if key.startswith("network."):

         self.add_event(

            "NETWORK",

            str(value),

            EventType.SYSTEM,

        )

         return

    ###############################################################
    # Active Window
    ###############################################################

        if key == "window.active":

         self.add_event(

            "ACTIVE WINDOW",

            str(value),

            EventType.SYSTEM,

        )

         return

    ###############################################################
    # Generic System
    ###############################################################

        self.add_event(

        "SYSTEM",

        f"{key} : {value}",

        EventType.SYSTEM,

    )
        
###############################################################################
# LIVE
###############################################################################

    def _blink(self):

     self.live_state = not self.live_state

     if self.live_state:

        color = "#00FF99"

     else:

        color = "#00AA55"

     self.live.setStyleSheet(

        f"""

        QLabel{{

            color:{color};

            font-weight:bold;

            background:transparent;

        }}

        """

    )
     
    ###############################################################################
# Search
###############################################################################

    def search(

    self,

    text,

):

     text = text.lower()

     for card in self.cards:

        visible = (

            text in card.event.title.lower()

            or

            text in card.event.description.lower()

        )

        card.setVisible(

            visible

        )

    ###############################################################################
# Clear
###############################################################################

    def clear_events(self):

     for card in self.cards:

        card.deleteLater()

     self.cards.clear()

     self.events.clear()
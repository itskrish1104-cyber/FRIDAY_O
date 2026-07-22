"""
===============================================================================
FRIDAY OS V6
Event Manager
===============================================================================

Central event bus used by every module in FRIDAY.

Voice
Vision
Memory
Telemetry
Developer Console
Timeline
Notifications
AI Panel

Everything publishes events here.
===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum

from PySide6.QtCore import QObject, Signal


# ============================================================================
# Event Types
# ============================================================================

class EventLevel(Enum):
    INFO = "INFO"
    SUCCESS = "SUCCESS"
    WARNING = "WARNING"
    ERROR = "ERROR"
    SYSTEM = "SYSTEM"


class EventCategory(Enum):
    SYSTEM = "SYSTEM"
    USER = "USER"
    AI = "AI"
    VOICE = "VOICE"
    VISION = "VISION"
    MEMORY = "MEMORY"
    NETWORK = "NETWORK"
    TELEMETRY = "TELEMETRY"
    PLUGIN = "PLUGIN"
    TASK = "TASK"


# ============================================================================
# Event Object
# ============================================================================

@dataclass
class FridayEvent:

    timestamp: str

    level: EventLevel

    category: EventCategory

    title: str

    description: str

    source: str = ""

    pinned: bool = False


# ============================================================================
# Event Manager
# ============================================================================

class EventManager(QObject):

    event_added = Signal(object)

    cleared = Signal()

    def __init__(self):

        super().__init__()

        self._events = []

        self.max_events = 1000

    # ------------------------------------------------------------------

    @staticmethod
    def _time():

        return datetime.now().strftime("%H:%M:%S")

    # ------------------------------------------------------------------

    def publish(
        self,
        category,
        level,
        title,
        description="",
        source=""
    ):

        event = FridayEvent(

            timestamp=self._time(),

            category=category,

            level=level,

            title=title,

            description=description,

            source=source

        )

        self._events.append(event)

        if len(self._events) > self.max_events:

            self._events.pop(0)

        self.event_added.emit(event)

    # ------------------------------------------------------------------

    def info(self, category, title, description="", source=""):

        self.publish(
            category,
            EventLevel.INFO,
            title,
            description,
            source
        )

    def success(self, category, title, description="", source=""):

        self.publish(
            category,
            EventLevel.SUCCESS,
            title,
            description,
            source
        )

    def warning(self, category, title, description="", source=""):

        self.publish(
            category,
            EventLevel.WARNING,
            title,
            description,
            source
        )

    def error(self, category, title, description="", source=""):

        self.publish(
            category,
            EventLevel.ERROR,
            title,
            description,
            source
        )

    def system(self, title, description=""):

        self.publish(
            EventCategory.SYSTEM,
            EventLevel.SYSTEM,
            title,
            description,
            "SYSTEM"
        )

    # ------------------------------------------------------------------

    def events(self):

        return list(self._events)

    # ------------------------------------------------------------------

    def clear(self):

        self._events.clear()

        self.cleared.emit()


# ============================================================================
# Global Instance
# ============================================================================

event_manager = EventManager()
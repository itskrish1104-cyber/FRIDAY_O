"""
===============================================================================

FRIDAY OS V6

Reactor State

Defines every operational state of the Reactor Engine.

===============================================================================
"""

from __future__ import annotations

from enum import Enum
from enum import auto


class ReactorState(Enum):

    ###########################################################################
    # Core States
    ###########################################################################

    OFFLINE = auto()

    BOOTING = auto()

    IDLE = auto()

    MONITORING = auto()

    THINKING = auto()

    LISTENING = auto()

    SPEAKING = auto()

    WORKING = auto()

    ###########################################################################
    # Alerts
    ###########################################################################

    WARNING = auto()

    CRITICAL = auto()

    ERROR = auto()

    ###########################################################################
    # Power
    ###########################################################################

    SHUTDOWN = auto()

    SLEEP = auto()

    RESTARTING = auto()

    ###########################################################################
    # Helper
    ###########################################################################

    @property
    def is_active(self):

        return self not in {

            ReactorState.OFFLINE,

            ReactorState.SHUTDOWN,

        }

    @property
    def is_warning(self):

        return self in {

            ReactorState.WARNING,

            ReactorState.CRITICAL,

            ReactorState.ERROR,

        }

    @property
    def is_voice(self):

        return self in {

            ReactorState.LISTENING,

            ReactorState.SPEAKING,

        }

    @property
    def is_processing(self):

        return self in {

            ReactorState.THINKING,

            ReactorState.WORKING,

        }

    def __str__(self):

        return self.name.title().replace("_", " ")
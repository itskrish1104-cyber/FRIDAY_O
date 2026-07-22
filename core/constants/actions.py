"""
###############################################################################
#
# FRIDAY OS
#
# Action Types
#
###############################################################################
"""

from enum import Enum


class Action(str, Enum):

    UNKNOWN = "unknown"

    OPEN = "open"
    CLOSE = "close"

    SEARCH = "search"

    PLAY = "play"
    PAUSE = "pause"
    STOP = "stop"

    READ = "read"
    WRITE = "write"

    CREATE = "create"
    DELETE = "delete"
    UPDATE = "update"

    COPY = "copy"
    PASTE = "paste"

    SHUTDOWN = "shutdown"
    RESTART = "restart"
    LOCK = "lock"

    VOLUME = "volume"
    BRIGHTNESS = "brightness"

    CHAT = "chat"

    CALCULATE = "calculate"
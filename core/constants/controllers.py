"""
###############################################################################
#
# FRIDAY OS
#
# Controller Types
#
###############################################################################
"""

from enum import Enum


class Controller(str, Enum):

    ASSISTANT = "assistant"

    APP = "app"

    BROWSER = "browser"

    FILE = "file"

    MEDIA = "media"

    SYSTEM = "system"

    TERMINAL = "terminal"

    VISION = "vision"

    MEMORY = "memory"

    VOICE = "voice"

    AUTOMATION = "automation"
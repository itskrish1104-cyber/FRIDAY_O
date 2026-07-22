"""
###############################################################################
#
# FRIDAY OS
#
# Keyword Matcher
#
###############################################################################
"""

from __future__ import annotations

from core.constants.actions import Action


class KeywordMatcher:

    ###########################################################################
    # Action Keywords
    ###########################################################################

    ACTION_KEYWORDS = {

        Action.OPEN: {
            "open",
            "launch",
            "start",
            "run",
        },

        Action.CLOSE: {
            "close",
            "quit",
            "exit",
            "terminate",
            "kill",
        },

        Action.SEARCH: {
            "search",
            "google",
            "find",
            "lookup",
            "look",
        },

        Action.CREATE: {
            "create",
            "make",
            "new",
            "generate",
        },

        Action.PLAY: {
            "play",
        },

        Action.STOP: {
            "stop",
            "pause",
        },

        Action.RESTART: {
            "restart",
            "reboot",
        },

        Action.SHUTDOWN: {
            "shutdown",
            "poweroff",
            "power",
            "turnoff",
        },

        Action.LOCK: {
            "lock",
        },
    }

    ###########################################################################
    # Match Action
    ###########################################################################

    def match_action(
        self,
        text: str,
    ):

        words = text.split()

        for action, keywords in self.ACTION_KEYWORDS.items():

            if any(word in keywords for word in words):

                return action

        return None
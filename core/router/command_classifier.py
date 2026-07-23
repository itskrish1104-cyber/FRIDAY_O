"""
###############################################################################
#
# FRIDAY OS
#
# Command Classifier
#
###############################################################################
"""

from __future__ import annotations

from core.constants.actions import Action


class CommandClassifier:

    """
    Determines whether a command
    is likely supported by the rule parser.
    """

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.keywords = {

            "open": Action.OPEN,

            "launch": Action.OPEN,

            "start": Action.OPEN,

            "close": Action.CLOSE,

            "search": Action.SEARCH,

            "find": Action.SEARCH,

            "create": Action.CREATE,

            "make": Action.CREATE,

            "play": Action.PLAY,

            "stop": Action.STOP,

            "restart": Action.RESTART,

            "shutdown": Action.SHUTDOWN,

            "lock": Action.LOCK,

        }

    ###########################################################################
    # Is Known
    ###########################################################################

    def is_known(
        self,
        text: str,
    ) -> bool:

        text = text.lower()

        return any(

            keyword in text

            for keyword in self.keywords

        )
"""
###############################################################################
#
# FRIDAY OS
#
# Smart AI Router
#
###############################################################################
"""

from __future__ import annotations

from core.router.command_classifier import CommandClassifier
from core.router.router_result import RouterResult


class AIRouter:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.classifier = CommandClassifier()

    ###########################################################################
    # Route
    ###########################################################################

    def route(
        self,
        text: str,
    ) -> RouterResult:

        if self.classifier.is_known(text):

            return RouterResult(

                use_parser=True,

                use_ai=False,

                reason="Known command",

            )

        return RouterResult(

            use_parser=False,

            use_ai=True,

            reason="Unknown command",

        )
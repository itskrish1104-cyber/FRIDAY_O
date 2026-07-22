"""
###############################################################################
#
# FRIDAY OS
#
# Intent Parser
#
###############################################################################
"""

from __future__ import annotations

from core.constants.actions import Action
from core.models.intent import Intent
from core.parser.entity_extractor import EntityExtractor
from core.parser.normalizer import TextNormalizer
from core.parser.keyword_matcher import KeywordMatcher


class IntentParser:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.normalizer = TextNormalizer()
        self.matcher = KeywordMatcher()
        self.extractor = EntityExtractor()
        self.context = ContextResolver()

    ###########################################################################
    # Parse
    ###########################################################################

    def parse(
        self,
        text: str,
    ) -> Intent:

        raw_input = text

        text = self.normalizer.normalize(text)

        action = self.matcher.match_action(text)

        if action is None:

            return Intent(
                raw_input=raw_input,
                action=Action.UNKNOWN,
                target="",
                parameters={},
            )

        words = text.split()

        #######################################################################
        # OPEN / CLOSE / PLAY / STOP / SEARCH
        #######################################################################

        if action in (
            Action.OPEN,
            Action.CLOSE,
            Action.PLAY,
            Action.STOP,
            Action.SEARCH,
        ):

            target = ""

            if len(words) > 1:

                target, parameters = self.extractor.extract(
    " ".join(words[1:])
)

            return Intent(
                raw_input=raw_input,
                action=action,
                target=target,
                parameters=parameters,
            )

        #######################################################################
        # CREATE
        #######################################################################

        if action == Action.CREATE:

            item_type = "folder"

            if "file" in words:

                item_type = "file"

            target = ""

            target, parameters = self.extractor.extract(text)

            parameters["type"] = item_type

            return Intent(
                raw_input=raw_input,
                action=Action.CREATE,
                target=target,
                parameters={
                    "type": item_type,
                },
            )

        #######################################################################
        # SYSTEM
        #######################################################################

        if action in (
            Action.RESTART,
            Action.SHUTDOWN,
            Action.LOCK,
        ):

            return Intent(
                raw_input=raw_input,
                action=action,
                target="",
                parameters={},
            )

        #######################################################################
        # UNKNOWN
        #######################################################################

        return Intent(
            raw_input=raw_input,
            action=Action.UNKNOWN,
            target="",
            parameters={},
        )
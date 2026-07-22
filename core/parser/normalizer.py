"""
###############################################################################
#
# FRIDAY OS
#
# Text Normalizer
#
###############################################################################
"""

from __future__ import annotations

import re


class TextNormalizer:

    FILLER_WORDS = {
        "please",
        "can",
        "could",
        "would",
        "you",
        "me",
        "the",
        "a",
        "an",
        "my",
        "for",
        "to",
        "kindly",
        "just",
    }

    ###########################################################################
    # Normalize
    ###########################################################################

    def normalize(
        self,
        text: str,
    ) -> str:

        text = text.lower().strip()

        text = re.sub(r"[^\w\s.]", "", text)

        words = []

        for word in text.split():

            if word not in self.FILLER_WORDS:

                words.append(word)

        return " ".join(words)
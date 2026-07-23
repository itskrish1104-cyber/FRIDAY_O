"""
###############################################################################
#
# FRIDAY OS
#
# Response Cleaner
#
###############################################################################
"""

from __future__ import annotations


class ResponseCleaner:

    ###########################################################################
    # Clean
    ###########################################################################

    def clean(
        self,
        text: str,
    ) -> str:

        text = text.strip()

        text = text.replace(
            "```json",
            "",
        )

        text = text.replace(
            "```",
            "",
        )

        return text.strip()
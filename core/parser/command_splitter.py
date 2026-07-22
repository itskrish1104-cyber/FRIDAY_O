"""
###############################################################################
#
# FRIDAY OS
#
# Command Splitter
#
###############################################################################
"""

from __future__ import annotations

import re


class CommandSplitter:

    ###########################################################################
    # Split Commands
    ###########################################################################

    def split(
        self,
        text: str,
    ) -> list[str]:

        text = re.sub(
            r"\bthen\b",
            " and ",
            text,
            flags=re.IGNORECASE,
        )

        parts = re.split(
            r"\band\b",
            text,
            flags=re.IGNORECASE,
        )

        commands = []

        for part in parts:

            part = part.strip()

            if part:

                commands.append(part)

        return commands
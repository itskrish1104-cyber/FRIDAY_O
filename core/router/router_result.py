"""
###############################################################################
#
# FRIDAY OS
#
# Router Result
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class RouterResult:

    use_parser: bool

    use_ai: bool

    reason: str = ""
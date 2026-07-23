"""
###############################################################################
#
# FRIDAY OS
#
# Tool
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Tool:

    name: str

    description: str

    parameters: list[str] = field(default_factory=list)
"""
###############################################################################
#
# FRIDAY OS
#
# AI Function Schema
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class AIFunction:

    action: str

    target: str

    parameters: dict = field(default_factory=dict)
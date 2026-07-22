"""
###############################################################################
#
# FRIDAY OS
#
# Event
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Event:

    name: str

    payload: dict = field(default_factory=dict)
"""
###############################################################################
#
# FRIDAY OS
#
# Task
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Task:

    controller: object

    method: str

    target: str

    parameters: dict = field(default_factory=dict)

    requires_confirmation: bool = False

    requires_internet: bool = False
"""
###############################################################################
#
# FRIDAY OS
#
# Resolved Target
#
###############################################################################
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class ResolvedTarget:

    kind: str

    value: str

    metadata: dict = field(default_factory=dict)
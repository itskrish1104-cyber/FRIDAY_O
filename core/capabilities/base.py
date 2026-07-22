"""
###############################################################################
#
# FRIDAY OS
#
# Base Capability
#
###############################################################################
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class BaseCapability(ABC):

    ###########################################################################
    # Can Handle
    ###########################################################################

    @abstractmethod
    def can_handle(self, intent) -> bool:
        """Return True if this capability supports the intent."""
        raise NotImplementedError

    ###########################################################################
    # Create Plan
    ###########################################################################

    @abstractmethod
    def create_plan(self, intent):
        """Convert an intent into a Plan."""
        raise NotImplementedError
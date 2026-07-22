"""
###############################################################################
#
# FRIDAY OS
#
# Base Plugin
#
###############################################################################
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class BasePlugin(ABC):

    """
    Base class for every FRIDAY plugin.
    """

    ###########################################################################
    # Name
    ###########################################################################

    @property
    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError

    ###########################################################################
    # Register
    ###########################################################################

    @abstractmethod
    def register(
        self,
        assistant,
    ) -> None:
        """
        Register controllers, capabilities,
        event listeners, etc.
        """
        raise NotImplementedError
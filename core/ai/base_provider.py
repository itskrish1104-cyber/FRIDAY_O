"""
###############################################################################
#
# FRIDAY OS
#
# Base AI Provider
#
###############################################################################
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class BaseAIProvider(ABC):

    """
    Base class for every AI provider.
    """

    ###########################################################################
    # Chat
    ###########################################################################

    @abstractmethod
    def chat(
        self,
        prompt: str,
    ) -> str:
        """
        Generate a response.
        """
        raise NotImplementedError
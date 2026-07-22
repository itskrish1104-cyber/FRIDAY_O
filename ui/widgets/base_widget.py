"""
===============================================================================

FRIDAY OS V6

Base Widget

Every UI component inherits from this.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtWidgets import QWidget


class BaseWidget(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.initialize()

    ###########################################################################
    # Override
    ###########################################################################

    def initialize(self):

        """
        Called after construction.

        Override in subclasses.
        """

        pass

    ###########################################################################
    # Refresh
    ###########################################################################

    def refresh(self):

        """
        Refresh widget state.
        """

        pass
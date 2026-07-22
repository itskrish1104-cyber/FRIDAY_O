"""
===============================================================================

FRIDAY OS V6

Base Window

Every V6 window inherits from this.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import (
    Qt,
)

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
)

from ui.v6.theme.theme import Theme


class BaseWindow(QWidget):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        ###############################################################
        # Window
        ###############################################################

        self.setObjectName("FRIDAYWindow")

        self.setAttribute(
            Qt.WA_StyledBackground,
            True,
        )

        self.setMinimumSize(
            1280,
            720,
        )

        ###############################################################
        # Root Layout
        ###############################################################

        self.root = QVBoxLayout(self)

        self.root.setContentsMargins(

            Theme.spacing.LG,

            Theme.spacing.LG,

            Theme.spacing.LG,

            Theme.spacing.LG,

        )

        self.root.setSpacing(

            Theme.spacing.LG,

        )

        ###############################################################
        # Theme
        ###############################################################

        self.setStyleSheet(self._stylesheet())

    ###########################################################################
    # Theme
    ###########################################################################

    def _stylesheet(self):

        c = Theme.colors

        r = Theme.radius

        return f"""

        QWidget#FRIDAYWindow {{

            background-color: {c.WINDOW.name()};

            color: {c.TEXT.name()};

        }}

        """

    ###########################################################################
    # API
    ###########################################################################

    def body(self):

        """
        Returns the root layout.
        """

        return self.root

    ###########################################################################
    # Resize Event
    ###########################################################################

    def resizeEvent(
        self,
        event,
    ):

        super().resizeEvent(event)

    ###########################################################################
    # Show Event
    ###########################################################################

    def showEvent(
        self,
        event,
    ):

        super().showEvent(event)

    ###########################################################################
    # Close Event
    ###########################################################################

    def closeEvent(
        self,
        event,
    ):

        super().closeEvent(event)
"""
===============================================================================

FRIDAY OS V6

Dashboard Panel

Reusable dashboard panel.

Every widget inherits from this class.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt

from PySide6.QtWidgets import (
    QLabel,
    QFrame,
    QVBoxLayout,
)


class DashboardPanel(QFrame):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(
        self,
        title: str,
    ):

        super().__init__()

        self.title = title

        self.title_label = None

        self.content = None

        self._build()

    ###########################################################################
    # Build
    ###########################################################################

    def _build(self):

        self.setObjectName(

            "DashboardPanel"

        )

        layout = QVBoxLayout(

            self

        )

        layout.setContentsMargins(

            18,
            18,
            18,
            18,

        )

        layout.setSpacing(

            14

        )

        ###############################################################

        self.title_label = QLabel(

            self.title.upper()

        )

        self.title_label.setObjectName(

            "DashboardPanelTitle"

        )

        self.title_label.setAlignment(

            Qt.AlignLeft

        )

        ###############################################################

        layout.addWidget(

            self.title_label

        )

        ###############################################################

        self.content = QVBoxLayout()

        self.content.setSpacing(

            8

        )

        layout.addLayout(

            self.content

        )

        layout.addStretch()

    ###########################################################################
    # Add Widget
    ###########################################################################

    def add_widget(

        self,

        widget,

    ):

        self.content.addWidget(

            widget

        )

    ###########################################################################
    # Add Layout
    ###########################################################################

    def add_layout(

        self,

        layout,

    ):

        self.content.addLayout(

            layout

        )

    ###########################################################################
    # Clear
    ###########################################################################

    def clear(self):

        while self.content.count():

            item = self.content.takeAt(

                0

            )

            widget = item.widget()

            if widget:

                widget.deleteLater()

    ###########################################################################
    # Title
    ###########################################################################

    def set_title(

        self,

        text: str,

    ):

        self.title = text

        self.title_label.setText(

            text.upper()

        )

    ###########################################################################
    # Get Title
    ###########################################################################

    def get_title(self):

        return self.title
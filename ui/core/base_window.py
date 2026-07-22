"""
===============================================================================

FRIDAY OS

Base Window

Every FRIDAY window inherits from this class.

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt

from PySide6.QtGui import (
    QColor,
    QPainter,
)

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
)


class BaseWindow(QMainWindow):

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        super().__init__()

        self.central = QWidget()

        self.setCentralWidget(
            self.central
        )

        self.layout = QVBoxLayout()

        self.layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        self.layout.setSpacing(
            0
        )

        self.central.setLayout(
            self.layout
        )

        self._configure()

    ###########################################################################
    # Configure
    ###########################################################################

    def _configure(self):

        self.setWindowTitle(
            "FRIDAY OS"
        )

        self.resize(
            1700,
            950,
        )

        self.setMinimumSize(
            1200,
            700,
        )

        self.setWindowFlag(
            Qt.Window
        )

    ###########################################################################
    # Background
    ###########################################################################

    def paintEvent(
        self,
        event,
    ):

        painter = QPainter(
            self
        )

        painter.fillRect(
            self.rect(),
            QColor(
                "#05060A"
            ),
        )

    ###########################################################################
    # Show Center
    ###########################################################################

    def show_centered(self):

        screen = self.screen()

        if screen is None:

            self.show()

            return

        geometry = screen.availableGeometry()

        x = geometry.center().x() - self.width() // 2

        y = geometry.center().y() - self.height() // 2

        self.move(
            x,
            y,
        )

        self.show()

    ###########################################################################
    # Add Widget
    ###########################################################################

    def add_widget(
        self,
        widget,
    ):

        self.layout.addWidget(
            widget
        )

    ###########################################################################
    # Clear Layout
    ###########################################################################

    def clear(self):

        while self.layout.count():

            item = self.layout.takeAt(0)

            widget = item.widget()

            if widget:

                widget.deleteLater()
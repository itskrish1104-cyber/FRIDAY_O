"""
===============================================================================

FRIDAY OS

Theme Manager

Centralized application Theme.

===============================================================================
"""

from __future__ import annotations
from ui.theme.theme import Theme

from PySide6.QtWidgets import QApplication
from ui.theme.stylesheet import Stylesheet


class ThemeManager:

    ###########################################################################
    # Constructor
    ###########################################################################

    def __init__(self):

        self.loaded = False

    ###########################################################################
    # Load
    ###########################################################################

    def load(self):

        self.loaded = True

        print("Theme Loaded.")

    ###########################################################################
    # Apply
    ###########################################################################

    def apply(self, app: QApplication):

        Theme.apply(app)

        stylesheet = """

        QWidget{

            background:#05060A;

            color:white;

            font-family:"SF Pro Display";

            font-size:11pt;

        }

        QPushButton{

            background:#10141D;

            border:1px solid #1F2A38;

            border-radius:10px;

            padding:8px;

        }

        QPushButton:hover{

            border:1px solid #00D9FF;

            background:#172433;

        }

        """

    

    @classmethod
    def apply(cls, app):
        app.setStyleSheet(
        Stylesheet.build()
    )

        print("Theme Applied.")
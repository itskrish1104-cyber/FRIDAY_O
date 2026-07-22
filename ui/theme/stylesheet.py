"""
===============================================================================

FRIDAY OS

Stylesheet

Global Qt stylesheet.

Every widget inherits this style.

===============================================================================
"""

from __future__ import annotations

from ui.theme.theme import Theme


class Stylesheet:
    """
    Global application stylesheet.
    """

    @staticmethod
    def build() -> str:

        return f"""

/* ========================================================================== */
/* GLOBAL */
/* ========================================================================== */

QWidget {{

    background: {Theme.WINDOW_BG.name()};

    color: {Theme.TEXT.name()};

    font-family: "{Theme.fonts.family()}";

    font-size: {Theme.fonts.BODY_SIZE}pt;

}}

/* ========================================================================== */
/* LABEL */
/* ========================================================================== */

QLabel {{

    background: transparent;

    color: {Theme.TEXT.name()};

}}

/* ========================================================================== */
/* PUSH BUTTON */
/* ========================================================================== */

QPushButton {{

    background: {Theme.PANEL_BG.name()};

    color: {Theme.TEXT.name()};

    border: 1px solid {Theme.BORDER.name()};

    border-radius: {Theme.RADIUS}px;

    padding: 8px 16px;

}}

QPushButton:hover {{

    border: 1px solid {Theme.ACCENT.name()};

}}

QPushButton:pressed {{

    background: {Theme.PRESSED.name()};

}}

QPushButton:disabled {{

    color: {Theme.DISABLED.name()};

    border: 1px solid {Theme.DISABLED.name()};

}}

/* ========================================================================== */
/* LINE EDIT */
/* ========================================================================== */

QLineEdit {{

    background: {Theme.PANEL_BG.name()};

    color: {Theme.TEXT.name()};

    border: 1px solid {Theme.BORDER.name()};

    border-radius: {Theme.RADIUS}px;

    padding-left: 12px;

}}

QLineEdit:focus {{

    border: 1px solid {Theme.ACCENT.name()};

}}

/* ========================================================================== */
/* TEXT EDIT */
/* ========================================================================== */

QTextEdit {{

    background: {Theme.CARD_BG.name()};

    color: {Theme.TEXT.name()};

    border: 1px solid {Theme.BORDER.name()};

    border-radius: {Theme.RADIUS}px;

}}

QPlainTextEdit {{

    background: {Theme.CARD_BG.name()};

    color: {Theme.TEXT.name()};

    border: 1px solid {Theme.BORDER.name()};

    border-radius: {Theme.RADIUS}px;

}}

/* ========================================================================== */
/* COMBO BOX */
/* ========================================================================== */

QComboBox {{

    background: {Theme.PANEL_BG.name()};

    color: {Theme.TEXT.name()};

    border: 1px solid {Theme.BORDER.name()};

    border-radius: {Theme.RADIUS}px;

    padding: 6px 10px;

}}

/* ========================================================================== */
/* CHECK BOX */
/* ========================================================================== */

QCheckBox {{

    color: {Theme.TEXT.name()};

}}

/* ========================================================================== */
/* TOOLTIP */
/* ========================================================================== */

QToolTip {{

    background: {Theme.PANEL_BG.name()};

    color: {Theme.TEXT.name()};

    border: 1px solid {Theme.ACCENT.name()};

}}

/* ========================================================================== */
/* SPLITTER */
/* ========================================================================== */

QSplitter::handle {{

    background: {Theme.WINDOW_BG.name()};

}}

QSplitter::handle:hover {{

    background: {Theme.ACCENT.name()};

}}

/* ========================================================================== */
/* SCROLL BAR */
/* ========================================================================== */

QScrollBar:vertical {{

    background: transparent;

    width: 10px;

}}

QScrollBar::handle:vertical {{

    background: {Theme.BORDER.name()};

    border-radius: 5px;

}}

QScrollBar::handle:vertical:hover {{

    background: {Theme.ACCENT.name()};

}}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {{

    height: 0px;

}}

QScrollBar:horizontal {{

    background: transparent;

    height: 10px;

}}

QScrollBar::handle:horizontal {{

    background: {Theme.BORDER.name()};

    border-radius: 5px;

}}

QScrollBar::handle:horizontal:hover {{

    background: {Theme.ACCENT.name()};

}}

QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal {{

    width: 0px;

}}

"""
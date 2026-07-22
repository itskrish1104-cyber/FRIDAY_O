"""
===============================================================================

FRIDAY OS V6

Section Title

Reusable heading widget.

Responsibilities
----------------
✔ Title
✔ Subtitle
✔ Accent Line
✔ Theme Support

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QFrame,
    QVBoxLayout,
)

from ui.theme.theme import Theme


class SectionTitle(QWidget):

    def __init__(
        self,
        title="",
        subtitle="",
        parent=None,
    ):

        super().__init__(parent)

        self._title = title
        self._subtitle = subtitle

        self._line_visible = True

        self._build_ui()

        self.set_title(title)

        self.set_subtitle(subtitle)

    # =========================================================================
    # UI
    # =========================================================================

    def _build_ui(self):

        self.layout = QVBoxLayout(self)

        self.layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        self.layout.setSpacing(4)

        self.title_label = QLabel()

        self.title_label.setFont(
            Theme.TITLE_FONT
        )

        self.title_label.setStyleSheet(
            f"""
            color:{Theme.TEXT.name()};
            background:transparent;
            """
        )

        self.subtitle_label = QLabel()

        self.subtitle_label.setFont(
            Theme.SMALL_FONT
        )

        self.subtitle_label.setStyleSheet(
            f"""
            color:{Theme.SUBTEXT.name()};
            background:transparent;
            """
        )

        self.line = QFrame()

        self.line.setFrameShape(
            QFrame.HLine
        )

        self.line.setFixedHeight(2)

        self.line.setStyleSheet(
            f"""
            background:{Theme.ACCENT.name()};
            border:none;
            border-radius:1px;
            """
        )

        self.layout.addWidget(
            self.title_label
        )

        self.layout.addWidget(
            self.subtitle_label
        )

        self.layout.addWidget(
            self.line
        )

            # =========================================================================
    # Public API
    # =========================================================================

    def set_title(self, text: str):

        self._title = text

        self.title_label.setText(text)

        self.updateGeometry()


    # -------------------------------------------------------------------------

    def title(self):

        return self._title


    # =========================================================================

    def set_subtitle(self, text: str):

        self._subtitle = text

        self.subtitle_label.setText(text)

        self.subtitle_label.setVisible(
            bool(text)
        )

        self.updateGeometry()


    # -------------------------------------------------------------------------

    def subtitle(self):

        return self._subtitle


    # =========================================================================
    # Accent Line
    # =========================================================================

    def show_line(self):

        self._line_visible = True

        self.line.show()


    # -------------------------------------------------------------------------

    def hide_line(self):

        self._line_visible = False

        self.line.hide()


    # -------------------------------------------------------------------------

    def line_visible(self):

        return self._line_visible


    # =========================================================================
    # Alignment
    # =========================================================================

    def set_alignment(self, alignment):

        self.title_label.setAlignment(alignment)

        self.subtitle_label.setAlignment(alignment)


    # =========================================================================
    # Accent Color
    # =========================================================================

    def set_accent_color(self, color):

        self.line.setStyleSheet(
            f"""
            background:{color.name()};
            border:none;
            border-radius:1px;
            """
        )


    # =========================================================================
    # Theme
    # =========================================================================

    def apply_theme(self):

        self.title_label.setFont(
            Theme.TITLE_FONT
        )

        self.subtitle_label.setFont(
            Theme.SMALL_FONT
        )

        self.title_label.setStyleSheet(
            f"""
            color:{Theme.TEXT.name()};
            background:transparent;
            """
        )

        self.subtitle_label.setStyleSheet(
            f"""
            color:{Theme.SUBTEXT.name()};
            background:transparent;
            """
        )

        self.line.setStyleSheet(
            f"""
            background:{Theme.ACCENT.name()};
            border:none;
            border-radius:1px;
            """
        )

        self.update()


    # =========================================================================
    # Convenience
    # =========================================================================

    def center(self):

        self.set_alignment(
            Qt.AlignCenter
        )


    # -------------------------------------------------------------------------

    def left(self):

        self.set_alignment(
            Qt.AlignLeft | Qt.AlignVCenter
        )


    # -------------------------------------------------------------------------

    def right(self):

        self.set_alignment(
            Qt.AlignRight | Qt.AlignVCenter
        )


    # =========================================================================
    # Size
    # =========================================================================

    def sizeHint(self):

        return self.layout.sizeHint()


    # -------------------------------------------------------------------------

    def minimumSizeHint(self):

        return self.layout.minimumSize()


    # =========================================================================
    # Debug
    # =========================================================================

    def __repr__(self):

        return (
            f"<SectionTitle "
            f"title='{self._title}'>"
        )
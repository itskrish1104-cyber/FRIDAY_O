"""
===============================================================================

FRIDAY OS V6

Base Panel

Structural parent of every dashboard widget.

Responsibilities
----------------
✔ Header
✔ Title
✔ Subtitle
✔ Status Widget
✔ Content Layout
✔ Footer
✔ Consistent Margins
✔ Theme Integration

NOT Responsible
---------------
✘ Painting
✘ Glass Effects
✘ Shadows
✘ Hover Effects
✘ Business Logic

===============================================================================
"""

from __future__ import annotations

from PySide6.QtCore import Qt

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QFrame,
    QHBoxLayout,
    QVBoxLayout,
    QSizePolicy,
)

from ui.theme.theme import Theme
from ui.widgets.glass_panel import GlassPanel

# StatusChip will be created later.
# Keeping the import optional avoids circular dependencies.
from ui.widgets.status_chip import StatusChip


class BasePanel(GlassPanel):
    """
    Structural parent of every FRIDAY widget.
    """

    # =========================================================================
    # Constructor
    # =========================================================================

    def __init__(
        self,
        title: str = "",
        subtitle: str = "",
        parent=None,
    ):

        super().__init__(parent)

        self.setObjectName("BasePanel")

        self._title = title
        self._subtitle = subtitle

        self._header_visible = True
        self._footer_visible = False
        self._divider_visible = True

        self._build_ui()

        self.set_title(title)
        self.set_subtitle(subtitle)

    # =========================================================================
    # UI
    # =========================================================================

    def _build_ui(self):

        self._create_main_layout()

        self._create_header()

        self._create_divider()

        self._create_content()

        self._create_footer()

    # =========================================================================
    # Main Layout
    # =========================================================================

    def _create_main_layout(self):

        self.main_layout = QVBoxLayout(self)

        self.main_layout.setContentsMargins(
            Theme.MARGIN,
            Theme.MARGIN,
            Theme.MARGIN,
            Theme.MARGIN,
        )

        self.main_layout.setSpacing(
            Theme.CONTENT_SPACING
        )

    # =========================================================================
    # Header
    # =========================================================================

    def _create_header(self):

        self.header_widget = QWidget()

        self.header_layout = QHBoxLayout(
            self.header_widget
        )

        self.header_layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        self.header_layout.setSpacing(
            Theme.HEADER_SPACING
        )

        self.main_layout.addWidget(
            self.header_widget
        )

        self._create_header_left()

        self._create_header_right()

    # =========================================================================
    # Left Header
    # =========================================================================

    def _create_header_left(self):

        self.left_widget = QWidget()

        self.left_layout = QVBoxLayout(
            self.left_widget
        )

        self.left_layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        self.left_layout.setSpacing(2)

        self.title_label = QLabel()

        self.title_label.setFont(
            Theme.TITLE_FONT
        )

        self.title_label.setStyleSheet(
            f"color:{Theme.TEXT.name()};"
        )

        self.subtitle_label = QLabel()

        self.subtitle_label.setFont(
            Theme.SUBTITLE_FONT
        )

        self.subtitle_label.setStyleSheet(
            f"color:{Theme.SUBTEXT.name()};"
        )

        self.left_layout.addWidget(
            self.title_label
        )

        self.left_layout.addWidget(
            self.subtitle_label
        )

        self.header_layout.addWidget(
            self.left_widget,
            1,
        )

    # =========================================================================
    # Right Header
    # =========================================================================

    def _create_header_right(self):

        self.right_widget = QWidget()

        self.right_layout = QHBoxLayout(
            self.right_widget
        )

        self.right_layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        self.right_layout.setSpacing(
            Theme.SMALL_PADDING
        )

        self.status_chip = StatusChip()

        self.right_layout.addStretch()

        self.right_layout.addWidget(
            self.status_chip
        )

        self.header_layout.addWidget(
            self.right_widget
        )

    # =========================================================================
    # Divider
    # =========================================================================

    def _create_divider(self):

        self.divider = QFrame()

        self.divider.setFrameShape(
            QFrame.HLine
        )

        self.divider.setFrameShadow(
            QFrame.Plain
        )

        self.divider.setStyleSheet(
            f"""
            background:{Theme.DIVIDER.name()};
            max-height:1px;
            min-height:1px;
            border:none;
            """
        )

        self.main_layout.addWidget(
            self.divider
        )

    # =========================================================================
    # Content
    # =========================================================================

    def _create_content(self):

        self.content_widget = QWidget()

        self.content_layout = QVBoxLayout(
            self.content_widget
        )

        self.content_layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        self.content_layout.setSpacing(
            Theme.CONTENT_SPACING
        )

        self.content_widget.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding,
        )

        self.main_layout.addWidget(
            self.content_widget,
            1,
        )

    # =========================================================================
    # Footer
    # =========================================================================

    def _create_footer(self):

        self.footer_widget = QWidget()

        self.footer_layout = QHBoxLayout(
            self.footer_widget
        )

        self.footer_layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        self.footer_widget.hide()

        self.main_layout.addWidget(
            self.footer_widget
        )


        # =========================================================================
# Public API
# =========================================================================

    def set_title(
    self,
    text: str,
):

     self._title = text

     self.title_label.setText(text)


# -------------------------------------------------------------------------


    def title(self):

     return self._title


# =========================================================================
# Subtitle
# =========================================================================

    def set_subtitle(
    self,
    text: str,
):

     self._subtitle = text

     self.subtitle_label.setText(text)

     self.subtitle_label.setVisible(
        bool(text)
    )


# -------------------------------------------------------------------------


    def subtitle(self):

     return self._subtitle


# =========================================================================
# Status
# =========================================================================

    def set_status(
    self,
    text: str,
):

     if hasattr(
        self.status_chip,
        "setText",
    ):
        self.status_chip.setText(text)

     elif hasattr(
        self.status_chip,
        "set_status",
    ):
        self.status_chip.set_status(text)


# -------------------------------------------------------------------------


    def status_widget(self):

     return self.status_chip


# =========================================================================
# Header
# =========================================================================

    def show_header(self):

     self.header_widget.show()


# -------------------------------------------------------------------------


    def hide_header(self):

     self.header_widget.hide()


# -------------------------------------------------------------------------


    def header_visible(self):

     return self.header_widget.isVisible()


# =========================================================================
# Divider
# =========================================================================

    def show_divider(self):

     self.divider.show()


# -------------------------------------------------------------------------


    def hide_divider(self):

     self.divider.hide()


# -------------------------------------------------------------------------


    def divider_visible(self):

     return self.divider.isVisible()


# =========================================================================
# Footer
# =========================================================================

    def show_footer(self):

     self.footer_widget.show()


# -------------------------------------------------------------------------


    def hide_footer(self):

     self.footer_widget.hide()


# -------------------------------------------------------------------------


    def footer_visible(self):

     return self.footer_widget.isVisible()


# =========================================================================
# Content
# =========================================================================

    def add_widget(
    self,
    widget,
):

     self.content_layout.addWidget(widget)


# -------------------------------------------------------------------------


    def add_layout(
    self,
    layout,
):

     self.content_layout.addLayout(layout)


# -------------------------------------------------------------------------


    def insert_widget(
    self,
    index,
    widget,
):

     self.content_layout.insertWidget(
        index,
        widget,
    )


# -------------------------------------------------------------------------


    def insert_layout(
    self,
    index,
    layout,
):

     self.content_layout.insertLayout(
        index,
        layout,
    )


# -------------------------------------------------------------------------


    def content(self):

     return self.content_layout


# =========================================================================
# Footer API
# =========================================================================

    def add_footer_widget(
    self,
    widget,
):

     self.footer_layout.addWidget(widget)


# -------------------------------------------------------------------------


    def add_footer_layout(
    self,
    layout,
):

     self.footer_layout.addLayout(layout)


# =========================================================================
# Header API
# =========================================================================

    def add_header_widget(
    self,
    widget,
):

     self.right_layout.addWidget(widget)


# -------------------------------------------------------------------------


    def clear_header(self):

     while self.right_layout.count():

        item = self.right_layout.takeAt(0)

        widget = item.widget()

        if widget is not None:

            widget.deleteLater()

     self.right_layout.addStretch()

     self.right_layout.addWidget(
        self.status_chip
    )
     
         # =========================================================================
    # Content Utilities
    # =========================================================================

    def clear_content(self):
        """
        Remove every widget and layout from the content area.
        """

        while self.content_layout.count():

            item = self.content_layout.takeAt(0)

            widget = item.widget()
            layout = item.layout()

            if widget is not None:
                widget.deleteLater()

            elif layout is not None:
                self._clear_layout(layout)


    # -------------------------------------------------------------------------

    def _clear_layout(self, layout):

        while layout.count():

            item = layout.takeAt(0)

            widget = item.widget()
            child_layout = item.layout()

            if widget is not None:
                widget.deleteLater()

            elif child_layout is not None:
                self._clear_layout(child_layout)


    # -------------------------------------------------------------------------

    def replace_content(
        self,
        widget,
    ):
        """
        Clear the current content and insert one widget.
        """

        self.clear_content()

        self.add_widget(widget)


    # -------------------------------------------------------------------------

    def remove_widget(
        self,
        widget,
    ):

        self.content_layout.removeWidget(widget)

        widget.setParent(None)


    # -------------------------------------------------------------------------

    def contains_widget(
        self,
        widget,
    ):

        for i in range(self.content_layout.count()):

            item = self.content_layout.itemAt(i)

            if item.widget() is widget:
                return True

        return False


    # =========================================================================
    # Stretch Helpers
    # =========================================================================

    def add_stretch(
        self,
        stretch=1,
    ):

        self.content_layout.addStretch(stretch)


    # -------------------------------------------------------------------------

    def insert_stretch(
        self,
        index,
        stretch=1,
    ):

        self.content_layout.insertStretch(
            index,
            stretch,
        )


    # =========================================================================
    # Margins
    # =========================================================================

    def set_panel_margins(
        self,
        left,
        top,
        right,
        bottom,
    ):

        self.main_layout.setContentsMargins(
            left,
            top,
            right,
            bottom,
        )


    # -------------------------------------------------------------------------

    def panel_margins(self):

        return self.main_layout.contentsMargins()


    # =========================================================================
    # Spacing
    # =========================================================================

    def set_content_spacing(
        self,
        spacing,
    ):

        self.content_layout.setSpacing(
            spacing
        )


    # -------------------------------------------------------------------------

    def content_spacing(self):

        return self.content_layout.spacing()


    # =========================================================================
    # Theme
    # =========================================================================

    def apply_theme(self):
        """
        Refresh BasePanel styling after a theme change.
        """

        self.title_label.setFont(
            Theme.TITLE_FONT
        )

        self.subtitle_label.setFont(
            Theme.SUBTITLE_FONT
        )

        self.title_label.setStyleSheet(
            f"color:{Theme.TEXT.name()};"
        )

        self.subtitle_label.setStyleSheet(
            f"color:{Theme.SUBTEXT.name()};"
        )

        self.divider.setStyleSheet(
            f"""
            background:{Theme.DIVIDER.name()};
            min-height:1px;
            max-height:1px;
            border:none;
            """
        )

        self.update()


    # =========================================================================
    # State Synchronization
    # =========================================================================

    def set_state(
        self,
        state,
    ):
        """
        Synchronize BasePanel with GlassPanel.
        """

        super().set_state(state)

        if hasattr(
            self.status_chip,
            "set_state",
        ):
            self.status_chip.set_state(state)


    # =========================================================================
    # Convenience
    # =========================================================================

    def set_online(self):

        self.set_status("ONLINE")

        self.active()


    # -------------------------------------------------------------------------

    def set_offline(self):

        self.set_status("OFFLINE")

        self.normal()


    # -------------------------------------------------------------------------

    def set_warning(self):

        self.set_status("WARNING")

        self.warning()


    # -------------------------------------------------------------------------

    def set_error(self):

        self.set_status("ERROR")

        self.error()


    # -------------------------------------------------------------------------

    def refresh_panel(self):
        """
        Refresh BasePanel and GlassPanel visuals.
        """

        self.apply_theme()

        self.refresh()

        # =========================================================================
    # Visibility API
    # =========================================================================

    def show_panel(self):
        """
        Show the panel.
        """

        self.show()


    # -------------------------------------------------------------------------

    def hide_panel(self):
        """
        Hide the panel.
        """

        self.hide()


    # -------------------------------------------------------------------------

    def toggle_panel(self):
        """
        Toggle panel visibility.
        """

        self.setVisible(
            not self.isVisible()
        )


    # =========================================================================
    # Enable / Disable
    # =========================================================================

    def lock(self):
        """
        Disable user interaction.
        """

        self.setEnabled(False)


    # -------------------------------------------------------------------------

    def unlock(self):
        """
        Enable user interaction.
        """

        self.setEnabled(True)


    # =========================================================================
    # Footer Utilities
    # =========================================================================

    def clear_footer(self):

        while self.footer_layout.count():

            item = self.footer_layout.takeAt(0)

            widget = item.widget()

            if widget is not None:
                widget.deleteLater()


    # =========================================================================
    # Header Utilities
    # =========================================================================

    def clear_right_header(self):

        while self.right_layout.count():

            item = self.right_layout.takeAt(0)

            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

        self.right_layout.addStretch()

        self.right_layout.addWidget(
            self.status_chip
        )


    # =========================================================================
    # Content Information
    # =========================================================================

    def widget_count(self):

        return self.content_layout.count()


    # -------------------------------------------------------------------------

    def is_empty(self):

        return self.widget_count() == 0


    # =========================================================================
    # Theme Reload
    # =========================================================================

    def reload_theme(self):
        """
        Reload the global theme.
        """

        self.apply_theme()

        self.update()


    # =========================================================================
    # Focus Helpers
    # =========================================================================

    def focus_panel(self):

        self.setFocus(
            Qt.OtherFocusReason
        )


    # -------------------------------------------------------------------------

    def unfocus_panel(self):

        self.clearFocus()


    # =========================================================================
    # Size Helpers
    # =========================================================================

    def set_expanding(self):

        self.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding,
        )


    # -------------------------------------------------------------------------

    def set_fixed_height_panel(
        self,
        height,
    ):

        self.setFixedHeight(height)


    # -------------------------------------------------------------------------

    def set_fixed_width_panel(
        self,
        width,
    ):

        self.setFixedWidth(width)


    # =========================================================================
    # Theme Hook
    # =========================================================================

    def refresh_theme(self):
        """
        Called whenever the global theme changes.
        Child panels may override this.
        """

        self.apply_theme()


    # =========================================================================
    # Virtual Hooks
    # =========================================================================

    def on_panel_shown(self):
        """
        Override in subclasses.
        """
        pass


    # -------------------------------------------------------------------------

    def on_panel_hidden(self):
        """
        Override in subclasses.
        """
        pass


    # -------------------------------------------------------------------------

    def on_theme_changed(self):
        """
        Override in subclasses.
        """
        pass


    # =========================================================================
    # Events
    # =========================================================================

    def showEvent(self, event):

        super().showEvent(event)

        self.on_panel_shown()


    # -------------------------------------------------------------------------

    def hideEvent(self, event):

        super().hideEvent(event)

        self.on_panel_hidden()


    # =========================================================================
    # Debug
    # =========================================================================

    def __repr__(self):

        return (
            f"<BasePanel "
            f"title='{self._title}' "
            f"widgets={self.widget_count()}>"
        )
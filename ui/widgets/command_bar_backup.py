from PySide6.QtWidgets import QLineEdit

from ui.widgets.base_widget import BaseWidget


class CommandBar(BaseWidget):

    def initialize(self):

        self.search = QLineEdit(self)

        self.search.setPlaceholderText(

            "Ask FRIDAY anything..."

        )
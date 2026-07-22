from PySide6.QtWidgets import QApplication

from ui.v6.window.base_window import BaseWindow

app = QApplication([])

window = BaseWindow()

window.resize(1200, 700)

window.show()

app.exec()
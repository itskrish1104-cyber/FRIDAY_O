from PySide6.QtWidgets import QApplication

from ui.v6.window.main_window import MainWindow

app = QApplication([])

window = MainWindow()

window.show()

app.exec()
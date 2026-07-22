import sys

from PySide6.QtWidgets import QApplication

from ui.control_room.control_room import ControlRoom

app = QApplication(sys.argv)

window = Dashboard()

window.resize(1600, 900)

window.show()

sys.exit(app.exec())
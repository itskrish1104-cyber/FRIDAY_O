import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
)

from ui.components.buttons.hud_button import HUDButton

app = QApplication(sys.argv)

window = QWidget()

layout = QVBoxLayout(window)

layout.addWidget(HUDButton("Start"))

layout.addWidget(HUDButton("Settings"))

layout.addWidget(HUDButton("Shutdown"))

window.resize(420,300)

window.show()

sys.exit(app.exec())
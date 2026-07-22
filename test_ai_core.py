import sys

from PySide6.QtWidgets import QApplication

from ui.splash.ai_core_widget_v5 import AICoreWidget

app = QApplication(sys.argv)

widget = AICoreWidget()

widget.resize(500, 500)

widget.show()

sys.exit(app.exec())
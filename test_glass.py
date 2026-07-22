import sys

from PySide6.QtWidgets import QApplication

from ui.components.base.glass_panel import GlassPanel

app = QApplication(sys.argv)

panel = GlassPanel()

panel.resize(600,400)

panel.show()

sys.exit(app.exec())
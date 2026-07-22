import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
)

from ui.widgets.glass_panel import GlassPanel
from ui.widgets.base_panel import BasePanel
from ui.widgets.status_chip import StatusChip
from ui.widgets.section_title import SectionTitle


app = QApplication(sys.argv)

window = QWidget()

window.setWindowTitle("FRIDAY UI Test")

layout = QVBoxLayout(window)


glass = GlassPanel()

glass.setMinimumHeight(120)

layout.addWidget(glass)


panel = BasePanel(
    title="Telemetry",
    subtitle="Framework Test",
)

panel.set_status("ONLINE")

layout.addWidget(panel)


chip = StatusChip()

chip.online()

layout.addWidget(chip)


title = SectionTitle(
    "SYSTEM",
    "Framework Components",
)

layout.addWidget(title)


window.resize(900, 700)

window.show()

sys.exit(app.exec())
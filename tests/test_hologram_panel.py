from PySide6.QtWidgets import QApplication

from ui.holograms.hologram_panel import HologramPanel

app = QApplication([])

panel = HologramPanel()

panel.resize(260, 150)

panel.show()

app.exec()
from PySide6.QtWidgets import QApplication

from ui.holograms.cpu_hologram import CPUHologram

app = QApplication([])

cpu = CPUHologram()

cpu.move(300,200)

cpu.set_cpu(42.8)

cpu.show()

app.exec()
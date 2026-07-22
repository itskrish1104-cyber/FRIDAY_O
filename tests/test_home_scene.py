from PySide6.QtWidgets import QApplication

from ui.scenes.home.home_scene import HomeScene

app = QApplication([])

scene = HomeScene()

scene.resize(1700, 950)

scene.show()

app.exec()
from PySide6.QtWidgets import QApplication
from PySide6.QtWidgets import QWidget

from core.scene_manager import SceneManager

app = QApplication([])

manager = SceneManager()

manager.register(

    "home",

    QWidget(),

)

manager.register(

    "settings",

    QWidget(),

)

manager.show_scene("home")

print(manager.current_scene())

print(manager.scene_names())
from PySide6.QtWidgets import QApplication

from ui.workspace.workspace import Workspace

app = QApplication([])

workspace = Workspace()

workspace.resize(

    1600,

    900,

)

workspace.show()

app.exec()
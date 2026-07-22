from PySide6.QtWidgets import QApplication

from ui.reactor.reactor_widget import ReactorWidget

app = QApplication([])

widget = ReactorWidget()

widget.resize(

    700,

    700,

)

widget.show()

app.exec()
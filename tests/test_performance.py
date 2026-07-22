import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from core.performance.performance_monitor import PerformanceMonitor

from PySide6.QtWidgets import QApplication

app = QApplication([])

m = PerformanceMonitor.instance()

m.updated.connect(print)

app.exec()
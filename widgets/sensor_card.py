from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout
from PySide6.QtCore import Qt
from widgets.gauge_widget import GaugeWidget


class SensorCard(QFrame):
    def __init__(self, title, widget=None):
        super().__init__()

        self.setObjectName("SensorCard")
        self.setFixedSize(260, 190)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-weight: 600; font-size: 14px;")

        layout.addWidget(title_label)

        if widget:
            layout.addWidget(widget)
        else:
            placeholder = QLabel("No Data")
            placeholder.setAlignment(Qt.AlignCenter)
            placeholder.setStyleSheet("color: gray;")
            layout.addWidget(placeholder)

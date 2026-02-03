from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QPushButton
)
from PySide6.QtCore import Qt

from widgets.sensor_card import SensorCard
from widgets.gauge_widget import GaugeWidget


class DashboardPage(QWidget):
    def __init__(self, toggle_theme_callback):
        super().__init__()
        self.toggle_theme = toggle_theme_callback
        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ================= TOP BAR =================
        top_bar_widget = QWidget()
        top_bar_widget.setStyleSheet("background-color: #1f5fbf;")

        top_bar = QHBoxLayout(top_bar_widget)
        top_bar.setContentsMargins(20, 12, 20, 12)

        title = QLabel("Sensor Monitoring System")
        title.setStyleSheet(
            "color: white; font-size: 16px; font-weight: 600;"
        )

        usb_status = QLabel("USB: Connected ●")
        usb_status.setStyleSheet("color: lightgreen; font-size: 13px;")

        top_bar.addWidget(title)
        top_bar.addStretch()
        top_bar.addWidget(usb_status)

        # ================= SENSOR GRID =================
        grid = QGridLayout()
        grid.setContentsMargins(20, 20, 20, 20)
        grid.setSpacing(18)

        # Light Sensor with Gauge
        grid.addWidget(
            SensorCard(
                "Light Sensor",
                GaugeWidget(0, 1000, "Lux")
            ),
            0, 0
        )

        # Other sensors (placeholders for now)
        grid.addWidget(SensorCard("Accelerometer"), 0, 1)
        grid.addWidget(SensorCard("Gyroscope"), 0, 2)

        grid.addWidget(SensorCard("LiDAR Distance"), 1, 0)
        grid.addWidget(SensorCard("Magnetometer"), 1, 1)
        grid.addWidget(SensorCard("Hall Sensor"), 1, 2)

        grid.addWidget(
            SensorCard("Temperature Sensor"),
            2, 0, 1, 3
        )

        # ================= BOTTOM BAR =================
        bottom_bar_widget = QWidget()
        bottom_bar_widget.setStyleSheet("background-color: #e0e0e0;")

        bottom_bar = QHBoxLayout(bottom_bar_widget)
        bottom_bar.setContentsMargins(20, 10, 20, 10)
        bottom_bar.setSpacing(15)

        bottom_bar.addWidget(QPushButton("LED Control"))
        bottom_bar.addWidget(QPushButton("II Tubes"))
        bottom_bar.addWidget(QPushButton("IR Illuminator"))

        bottom_bar.addStretch()

        theme_btn = QPushButton("Toggle Theme")
        theme_btn.clicked.connect(self.toggle_theme)

        bottom_bar.addWidget(theme_btn)
        bottom_bar.addWidget(QPushButton("Home"))

        # ================= ASSEMBLE =================
        main_layout.addWidget(top_bar_widget)
        main_layout.addLayout(grid)
        main_layout.addStretch()
        main_layout.addWidget(bottom_bar_widget)

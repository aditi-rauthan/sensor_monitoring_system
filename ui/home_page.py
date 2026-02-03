from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QComboBox,
    QVBoxLayout, QHBoxLayout, QMessageBox
)
from PySide6.QtCore import Qt, Signal
from usb.usb_manager import get_usb_devices


class HomePage(QWidget):
    go_to_dashboard = Signal()

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sensor Monitoring System")
        self.setFixedSize(700, 450)

        self.setup_ui()
        self.load_usb_devices()
        self.setup_connections()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 30, 40, 30)
        main_layout.setSpacing(25)

        title = QLabel("Sensor Monitoring System")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: 600;")
        main_layout.addWidget(title)

        usb_label = QLabel("Select USB Device:")
        self.usb_dropdown = QComboBox()
        self.usb_dropdown.setFixedHeight(30)

        main_layout.addWidget(usb_label)
        main_layout.addWidget(self.usb_dropdown)

        button_layout = QHBoxLayout()
        self.refresh_button = QPushButton("Refresh")
        self.connect_button = QPushButton("Connect")
        self.connect_button.setEnabled(False)

        button_layout.addWidget(self.refresh_button)
        button_layout.addWidget(self.connect_button)
        main_layout.addLayout(button_layout)

        main_layout.addStretch()

        self.status_label = QLabel("Status: Not Connected")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: gray;")
        main_layout.addWidget(self.status_label)

    def setup_connections(self):
        self.refresh_button.clicked.connect(self.load_usb_devices)
        self.usb_dropdown.currentIndexChanged.connect(self.on_device_selected)
        self.connect_button.clicked.connect(self.on_connect_clicked)

    def load_usb_devices(self):
        self.usb_dropdown.setEnabled(False)
        self.usb_dropdown.blockSignals(True)
        self.usb_dropdown.clear()

        self.usb_dropdown.addItem("Select device")
        self.usb_dropdown.addItem("SIMULATED_USB_DEVICE")

        for device in get_usb_devices():
            self.usb_dropdown.addItem(device)

        self.usb_dropdown.setCurrentIndex(0)
        self.usb_dropdown.blockSignals(False)
        self.usb_dropdown.setEnabled(True)

        self.connect_button.setEnabled(False)
        self.status_label.setText("Status: Not Connected")

    def on_device_selected(self):
        if self.usb_dropdown.currentText() != "Select device":
            self.connect_button.setEnabled(True)
        else:
            self.connect_button.setEnabled(False)

    def on_connect_clicked(self):
        selected = self.usb_dropdown.currentText()

        if selected != "SIMULATED_USB_DEVICE":
            QMessageBox.information(
                self,
                "Invalid Device",
                "Please select SIMULATED_USB_DEVICE.\n"
                "Real hardware is required for COM ports."
            )
            return

        msg = QMessageBox(self)
        msg.setWindowTitle("USB Connected")
        msg.setText(
            "USB Connected Successfully\n\n"
            f"Device: {selected}\n"
            "Data: 1"
        )
        msg.setStandardButtons(QMessageBox.Ok | QMessageBox.Yes)
        msg.button(QMessageBox.Yes).setText("Go to Dashboard")

        if msg.exec() == QMessageBox.Yes:
            self.go_to_dashboard.emit()

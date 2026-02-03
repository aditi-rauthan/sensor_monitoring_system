from PySide6.QtWidgets import QWidget, QStackedWidget, QVBoxLayout
from ui.home_page import HomePage
from ui.dashboard_page import DashboardPage


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sensor Monitoring System")
        self.setFixedSize(980, 650)

        self.is_dark = False
        self.load_theme("light")

        self.stack = QStackedWidget()

        self.home_page = HomePage()
        self.dashboard_page = DashboardPage(self.toggle_theme)

        self.stack.addWidget(self.home_page)
        self.stack.addWidget(self.dashboard_page)

        layout = QVBoxLayout(self)
        layout.addWidget(self.stack)

        self.home_page.go_to_dashboard.connect(self.show_dashboard)

    def show_dashboard(self):
        self.stack.setCurrentWidget(self.dashboard_page)

    def toggle_theme(self):
        self.is_dark = not self.is_dark
        self.load_theme("dark" if self.is_dark else "light")

    def load_theme(self, theme):
        with open(f"styles/{theme}.qss", "r") as f:
            self.setStyleSheet(f.read())

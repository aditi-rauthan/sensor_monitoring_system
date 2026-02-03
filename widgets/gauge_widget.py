import math
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen, QColor
from PySide6.QtCore import Qt, QTimer


class GaugeWidget(QWidget):
    def __init__(self, min_value=0, max_value=1000, unit="Lux"):
        super().__init__()

        self.min_value = min_value
        self.max_value = max_value
        self.unit = unit
        self.value = 0

        self.setMinimumSize(160, 160)

        # Dummy data animation (will be replaced by USB)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_dummy_value)
        self.timer.start(100)

    def update_dummy_value(self):
        self.value += 15
        if self.value > self.max_value:
            self.value = self.min_value
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        w = self.width()
        h = self.height()
        center = w / 2
        radius = min(w, h) / 2 - 10

        # ----- Draw outer circle -----
        pen = QPen(QColor("#cccccc"), 4)
        painter.setPen(pen)
        painter.drawEllipse(center - radius, center - radius, radius * 2, radius * 2)

        # ----- Draw ticks -----
        for i in range(0, 11):
            angle = -120 + (i * 240 / 10)
            rad = math.radians(angle)

            x1 = center + math.cos(rad) * (radius - 10)
            y1 = center + math.sin(rad) * (radius - 10)
            x2 = center + math.cos(rad) * radius
            y2 = center + math.sin(rad) * radius

            painter.drawLine(x1, y1, x2, y2)

        # ----- Draw needle -----
        value_angle = -120 + (self.value - self.min_value) / (
            self.max_value - self.min_value
        ) * 240

        rad = math.radians(value_angle)
        needle_length = radius - 20

        x = center + math.cos(rad) * needle_length
        y = center + math.sin(rad) * needle_length

        pen = QPen(QColor("red"), 3)
        painter.setPen(pen)
        painter.drawLine(center, center, x, y)

        # ----- Draw center dot -----
        painter.setBrush(QColor("red"))
        painter.drawEllipse(center - 4, center - 4, 8, 8)

        # ----- Draw value text -----
        painter.setPen(QColor("#333333"))
        painter.drawText(
            0,
            center + 25,
            w,
            30,
            Qt.AlignCenter,
            f"{int(self.value)} {self.unit}",
        )

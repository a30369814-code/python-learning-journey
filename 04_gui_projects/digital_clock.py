import sys
from PyQt5.QtCore import QTime, QTimer, Qt
from PyQt5.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget


class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel()
        self.timer = QTimer(self)
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Digital Clock")
        layout = QVBoxLayout(self)
        layout.addWidget(self.time_label)
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("font-size: 72px; color: #26ff00; background: black;")
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def update_time(self):
        self.time_label.setText(QTime.currentTime().toString("HH:mm:ss"))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())

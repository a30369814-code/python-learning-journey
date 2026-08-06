import sys
from PyQt5.QtCore import QTime, QTimer, Qt
from PyQt5.QtWidgets import QApplication, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget


class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0, 0, 0, 0)
        self.timer = QTimer(self)
        self.time_label = QLabel("00:00:00.00")
        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.reset_button = QPushButton("Reset")
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Stopwatch")
        self.time_label.setAlignment(Qt.AlignCenter)
        buttons = QHBoxLayout()
        for button in (self.start_button, self.stop_button, self.reset_button):
            buttons.addWidget(button)
        layout = QVBoxLayout(self)
        layout.addWidget(self.time_label)
        layout.addLayout(buttons)
        self.setStyleSheet("QLabel{font-size:56px;background:#00d0ff;padding:20px;border-radius:16px;} QPushButton{font-size:24px;padding:12px;}")
        self.start_button.clicked.connect(lambda: self.timer.start(10))
        self.stop_button.clicked.connect(self.timer.stop)
        self.reset_button.clicked.connect(self.reset)
        self.timer.timeout.connect(self.update_display)

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.time_label.setText(self.format_time())

    def format_time(self):
        return f"{self.time.hour():02}:{self.time.minute():02}:{self.time.second():02}.{self.time.msec() // 10:02}"

    def update_display(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(self.format_time())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    stopwatch = Stopwatch()
    stopwatch.show()
    sys.exit(app.exec_())

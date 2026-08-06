"""Learning notes preserved from Day10.py.
Many examples are intentionally commented so they can be reviewed independently.
"""

# PyQt5:

# import sys
# from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton


# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setGeometry(700, 300, 500, 500)
#         self.button = QPushButton("Click me!", self)
#         self.label = QLabel("Hello")
#         self.initUI()

#     def initUI(self):
#         self.button.setGeometry(150, 200, 200, 100)
#         self.button.setStyleSheet("font-size: 30px;")
#         self.button.clicked.connect(self.on_click)

#     def on_click(self):
#       print("Button clicked")
#       self.button.setText("clicked")
#       self.button.setDisabled(True)


# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())






# # PyQt5:

# import sys
# from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QCheckBox
# from PyQt5.QtCore import Qt


# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setGeometry(700, 300, 500, 500)
#         self.checkbox = QCheckBox("Do you like food", self)
#         self.initUI()

#     def initUI(self):
#       self.checkbox.setGeometry(10, 0, 500, 100)
#       self.checkbox.setStyleSheet(
#     "font-size: 30px;"
#     "font-family: Arial;")


#       self.checkbox.setChecked(False)
#       self.checkbox.stateChanged.connect(self.checkbox_Changed)
    

#     def checkbox_Changed(self, state):
#       if self.checkbox.isChecked():
#         print("You like food")
#       else:
#         print("You don't like food")



# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())








# # PyQt5:

# import sys
# from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QCheckBox, QRadioButton, QButtonGroup
# from PyQt5.QtCore import Qt


# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setGeometry(700, 300, 500, 500)
#         self.Radio1 = QRadioButton("Visa", self)
#         self.Radio2 = QRadioButton("Mastercard", self)
#         self.Radio3 = QRadioButton("Gift Card", self)
#         self.Radio4 = QRadioButton("In-Store", self)
#         self.Radio5 = QRadioButton("Online", self)
#         self.button_group1 = QButtonGroup(self)
#         self.button_group2 = QButtonGroup(self)

#         self.initUI()

#     def initUI(self):
#       self.Radio1.setGeometry(0, 0, 300, 50)       
#       self.Radio2.setGeometry(0, 50, 300, 50)
#       self.Radio3.setGeometry(0, 100, 300, 50)
#       self.Radio4.setGeometry(0, 150, 300, 50)
#       self.Radio5.setGeometry(0, 200, 300, 50)


#       self.setStyleSheet("QRadioButton{"
#                         "font-size: 40px;"
#                         "font-family: Arial;"
#                         "padding: 10px;"
#                         "}")

#       self.button_group1.addButton(self.Radio1)
#       self.button_group1.addButton(self.Radio2)
#       self.button_group1.addButton(self.Radio3)
#       self.button_group2.addButton(self.Radio4)
#       self.button_group2.addButton(self.Radio5)

#       self.Radio1.toggled.connect(self.Radio_button_changed)
#       self.Radio2.toggled.connect(self.Radio_button_changed)
#       self.Radio3.toggled.connect(self.Radio_button_changed)
#       self.Radio4.toggled.connect(self.Radio_button_changed)
#       self.Radio5.toggled.connect(self.Radio_button_changed)

#     def Radio_button_changed(self):
#       Radio_button = self.sender()
#       if Radio_button.isChecked():
#         print(f"{Radio_button.text()} is selected")


# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())







# PyQt5:

# import sys
# from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QCheckBox, QRadioButton, QButtonGroup, QLineEdit, QPushButton
# from PyQt5.QtCore import Qt


# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setGeometry(700, 300, 500, 500)
#         self.line_edit = QLineEdit(self)
#         self.button = QPushButton("Submit", self)
#         self.initUI()


#     def initUI(self):
#       self.line_edit.setGeometry(10, 10,200, 40 )
#       self.button.setGeometry(210, 10, 100, 40)
#       self.line_edit.setStyleSheet("font-size: 25px;"
#                                    "font-family: Arial")
#       self.button.setStyleSheet("font-size: 25px;"
#                                    "font-family: Arial")

#       self.line_edit.setPlaceholderText("Enter your name")

#       self.button.clicked.connect(self.submit)


#     def submit(self):
#       text = self.line_edit.text()
#       print(f"hello {text}")


# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())






# PyQt5

# import sys
# from PyQt5.QtWidgets import (
#     QApplication,
#     QMainWindow,
#     QPushButton,
#     QWidget,
#     QHBoxLayout,
# )


# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()

#         self.button1 = QPushButton("#1")
#         self.button2 = QPushButton("#2")
#         self.button3 = QPushButton("#3")

#         self.initUI()

#     def initUI(self):
#         central_widget = QWidget()
#         self.setCentralWidget(central_widget)

#         hbox = QHBoxLayout()

#         hbox.addWidget(self.button1)
#         hbox.addWidget(self.button2)
#         hbox.addWidget(self.button3)

#         central_widget.setLayout(hbox)

#         self.button1.setObjectName("button1")
#         self.button2.setObjectName("button2")
#         self.button3.setObjectName("button3")

#         self.setStyleSheet("""
#         QPushButton{
#           font-size: 40px;
#           font-family: Arial;
#           padding: 15px 75px;
#           margin: 20px;
#           border: 3px solid;
#           border-radius: 15px;
#         }
#         QPushButton#button1{
#         background-color: red;
#         }
#         QPushButton#button2{
#         background-color: blue;
#         }
#         QPushButton#button3{
#         background-color: green;
#         }


#         """)


# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())





# PyQt5
# import sys
# from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
# from PyQt5.QtCore import QTimer, QTime, Qt

# class DigitalClock(QWidget):

#     def __init__(self):
#         super().__init__()

#         self.time_label = QLabel("12:00:00", self)
#         self.timer = QTimer(self)

#         self.initUI()

#     def initUI(self):
#         self.setWindowTitle("Digital Clock")
#         self.setGeometry(600, 400, 300, 100)

#         vbox = QVBoxLayout()
#         vbox.addWidget(self.time_label)
#         self.setLayout(vbox)

#         self.time_label.setAlignment(Qt.AlignCenter)

#         self.time_label.setStyleSheet(
#             "font-size: 150px;"
#             "font-family: Arial;"
#             "color: #26ff00;"
#         )

#         self.setStyleSheet("background-color: black;")

#         self.update_time()

#         self.timer.timeout.connect(self.update_time)
#         self.timer.start(1000)

#     def update_time(self):
#         current_time = QTime.currentTime().toString("hh:mm:ss AP")
#         self.time_label.setText(current_time)

# if __name__ == "__main__":
#   app = QApplication(sys.argv)
#   clock =  DigitalClock()
#   clock.show()
#   sys.exit(app.exec_())






# PyQt5
# import sys
# from PyQt5.QtWidgets import (
#     QApplication,
#     QWidget,
#     QLabel,
#     QPushButton,
#     QVBoxLayout,
#     QHBoxLayout,
# )
# from PyQt5.QtCore import QTimer, QTime, Qt


# class Stopwatch(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.time = QTime(0, 0, 0, 0)

#         self.time_label = QLabel("00:00:00.00", self)
#         self.start_button = QPushButton("Start", self)
#         self.stop_button = QPushButton("Stop", self)
#         self.reset_button = QPushButton("Reset", self)

#         self.timer = QTimer(self)

#         self.initUI()

#     def initUI(self):
#         self.setWindowTitle("Stopwatch")

#         vbox = QVBoxLayout()
#         hbox = QHBoxLayout()

#         self.time_label.setAlignment(Qt.AlignCenter)

#         hbox.addWidget(self.start_button)
#         hbox.addWidget(self.stop_button)
#         hbox.addWidget(self.reset_button)

#         vbox.addWidget(self.time_label)
#         vbox.addLayout(hbox)

#         self.setLayout(vbox)

#         self.setStyleSheet("""
#             QPushButton, QLabel {
#                 padding: 20px;
#                 font-weight: bold;
#                 font-family: Calibri;
#             }

#             QPushButton {
#                 font-size: 30px;
#             }

#             QLabel {
#                 font-size: 70px;
#                 background-color: #00d0ff;
#                 border-radius: 20px;
#             }
#         """)

#         self.start_button.clicked.connect(self.start)
#         self.stop_button.clicked.connect(self.stop)
#         self.reset_button.clicked.connect(self.reset)

#         self.timer.timeout.connect(self.update_display)

#     def start(self):
#         self.timer.start(10)

#     def stop(self):
#         self.timer.stop()

#     def reset(self):
#         self.timer.stop()
#         self.time = QTime(0, 0, 0, 0)
#         self.time_label.setText(self.format_time(self.time))

#     def format_time(self, time):
#         hours = time.hour()
#         minutes = time.minute()
#         seconds = time.second()
#         milliseconds = time.msec() // 10

#         return f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"

#     def update_display(self):
#         self.time = self.time.addMSecs(10)
#         self.time_label.setText(self.format_time(self.time))


# if __name__ == "__main__":
#     app = QApplication(sys.argv)

#     stopwatch = Stopwatch()
#     stopwatch.show()

#     sys.exit(app.exec_())
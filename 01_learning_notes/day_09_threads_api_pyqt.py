"""Learning notes preserved from Day09.py.
Many examples are intentionally commented so they can be reviewed independently.
"""

# import threading
# import time

# def walk_dog(first, last):
#   time.sleep(8)
#   print(f"you finish walking  {first} {last}")

# def take_out_trash():
#   time.sleep(2)
#   print("You take out the trash")

# def get_maill():
#   time.sleep(4)
#   print("You get the maill")

# chore1 = threading.Thread(target=walk_dog, args=("Scooby", "Doo" ))
# chore1.start()

# chore2 = threading.Thread(target=take_out_trash)
# chore2.start()

# chore3 = threading.Thread(target=get_maill)
# chore3.start()

# chore1.join()
# chore2.join()
# chore3.join()

# print("All chores are complete!")







# How to connected API: 


# import requests


# base_url = "https://pokeapi.co/api/v2/"

# def get_pokemon_info(name):
#   url = f"{base_url}/pokemon/{name}"
#   response = requests.get(url)
  
#   if response.status_code == 200:
#     pokemon_data = response.json()
#     return pokemon_data
#   else:
#     print(f"Failef to retrive data {response.status_code}")

# pokemon_name = "Typhlosion"
# get_pokemon_info = get_pokemon_info(pokemon_name)


# if get_pokemon_info:
#   print(f"Name: {get_pokemon_info["name"].capitalize()}")
#   print(f"Id: {get_pokemon_info["id"]}")
#   print(f"Height: {get_pokemon_info["height"]}")
#   print(f"Weight: {get_pokemon_info["weight"]}")






# PyQt5:


import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QLabel,
    QWidget,
    QGridLayout,
)
from PyQt5.QtGui import QIcon


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My cool first GUI")
        self.setGeometry(700, 300, 500, 500)
        self.setWindowIcon(QIcon("profile_pic.jpg"))

        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        label1 = QLabel("#1")
        label2 = QLabel("#2")
        label3 = QLabel("#3")
        label4 = QLabel("#4")
        label5 = QLabel("#5")

        label1.setStyleSheet("background-color: #ccebff;")
        label2.setStyleSheet("background-color: yellow;")
        label3.setStyleSheet("background-color: green;")
        label4.setStyleSheet("background-color: blue;")
        label5.setStyleSheet("background-color: purple;")


        grid = QGridLayout()

        grid.addWidget(label1, 0, 0)
        grid.addWidget(label2, 0, 1)
        grid.addWidget(label3, 1, 0)
        grid.addWidget(label4, 1, 1)
        grid.addWidget(label5, 2, 2)

        central_widget.setLayout(grid)


        # layout = QGridLayout()

        # layout.addWidget(label1, 0, 0)
        # layout.addWidget(label2, 0, 1)
        # layout.addWidget(label3, 1, 0)
        # layout.addWidget(label4, 1, 1)
        # layout.addWidget(label5, 2, 0, 1, 2)

        # central_widget.setLayout(layout)


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
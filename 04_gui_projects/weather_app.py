import os
import sys
import requests
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_input = QLineEdit()
        self.button = QPushButton("Get weather")
        self.temperature_label = QLabel()
        self.description_label = QLabel()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Weather App")
        layout = QVBoxLayout(self)
        prompt = QLabel("Enter the city:")
        for widget in (prompt, self.city_input, self.button, self.temperature_label, self.description_label):
            widget.setAlignment(Qt.AlignCenter)
            layout.addWidget(widget)
        self.setStyleSheet("QLabel,QLineEdit,QPushButton{font-size:28px;padding:8px;}")
        self.button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key = os.getenv("OPENWEATHER_API_KEY")
        city = self.city_input.text().strip()
        if not api_key:
            self.show_error("Set OPENWEATHER_API_KEY first.")
            return
        if not city:
            self.show_error("Please enter a city.")
            return
        try:
            response = requests.get(
                "https://api.openweathermap.org/data/2.5/weather",
                params={"q": city, "appid": api_key, "units": "metric"},
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()
            self.temperature_label.setText(f"{data['main']['temp']:.0f}°C")
            self.description_label.setText(data["weather"][0]["description"].title())
        except requests.exceptions.HTTPError:
            self.show_error("City not found or API request rejected.")
        except requests.exceptions.RequestException as error:
            self.show_error(f"Network error: {error}")

    def show_error(self, message):
        self.temperature_label.setText(message)
        self.description_label.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())

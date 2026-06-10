import sys
import requests
from PyQt6.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, 
                             QPushButton, QVBoxLayout, QTextEdit, QMessageBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        # 1. Main Window Settings
        self.setWindowTitle("ClimaBit")
        self.setGeometry(100, 100, 420, 480)
        self.setStyleSheet("background-color: #1e1e2e; color: #cdd6f4;") 
        
        # 2. Main Vertical Layout Setup
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        # 3. Heading
        self.title_label = QLabel("📊 Weather Analytics", self)
        self.title_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("color: #89b4fa; margin-top: 10px;") 
        layout.addWidget(self.title_label)
        
        # 4. Input field
        self.city_input = QLineEdit(self)
        self.city_input.setPlaceholderText("Enter city name...")
        self.city_input.setFont(QFont("Arial", 11))
        self.city_input.setStyleSheet("""
            QLineEdit {
                border: 2px solid #45475a;
                border-radius: 8px;
                padding: 8px;
                background-color: #313244;
                color: #cdd6f4;
            }
            QLineEdit:focus {
                border: 2px solid #89b4fa;
            }
        """)
        self.city_input.returnPressed.connect(self.fetch_weather) # Enter key shortcut
        layout.addWidget(self.city_input)
        
        # 5. Fetch Button
        self.btn = QPushButton("Fetch Data", self)
        self.btn.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn.setStyleSheet("""
            QPushButton {
                background-color: #89b4fa;
                color: #11111b;
                border-radius: 8px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #b4befe;
            }
        """)
        self.btn.clicked.connect(self.fetch_weather) # Connect click event
        layout.addWidget(self.btn)
        
        # 6. Display Area
        self.result_area = QTextEdit(self)
        self.result_area.setFont(QFont("Courier New", 11))
        self.result_area.setReadOnly(True)
        self.result_area.setStyleSheet("""
            QTextEdit {
                background-color: #181825;
                border: 1px solid #313244;
                border-radius: 8px;
                padding: 10px;
                color: #a6e3a1; 
            }
        """)
        layout.addWidget(self.result_area)
        
        self.setLayout(layout)

    def fetch_weather(self):
        """Now structurally positioned correctly inside the class workflow"""
        city = self.city_input.text().strip()
        
        if not city:
            QMessageBox.warning(self, "Input Error", "Please enter a valid city name.")
            return
            
        URL = f"https://wttr.in/{city}?format=j1"
        
        try:
            response = requests.get(URL, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                current = data["current_condition"][0]
                
                # Pulling parameters
                temp = current["temp_C"]
                humidity = current["humidity"]
                desc = current["weatherDesc"][0]["value"]
                feels_like = current["FeelsLikeC"]
                wind_speed = current["windspeedKmph"]
                wind_dir = current["winddir16Point"]
                uv_index = current["uvIndex"]
                visibility = current["visibility"]
                cloud_cover = current["cloudcover"]
                
                report = (
                    f"🌍 City : {city.upper()}\n"
                    f"=========================================\n"
                    f"📈 Core Condition : {desc}\n"
                    f"🌡️ Temperature :    {temp}°C  (Feels Like: {feels_like}°C)\n"
                    f"💧 Humidity :       {humidity}%\n"
                    f"☁️ Cloud Cover :    {cloud_cover}%\n"
                    f"💨 Wind Profile :   {wind_speed} Kmph ({wind_dir})\n"
                    f"☀️ UV Exposure :    Index {uv_index}\n"
                    f"👁️ Visibility :     {visibility} km\n"
                    
                )
                self.result_area.setText(report)
            else:
                QMessageBox.critical(self, "API Error", f"Could not pull data for '{city}'.")
        except Exception as e:
            QMessageBox.critical(self, "Network Error", f"Connection failed:\n{e}")

# --- Execution ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec())
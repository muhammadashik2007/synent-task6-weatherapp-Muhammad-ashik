# synent-task6-weatherapp-Muhammad-ashik
# 🌦️ Weather App using Python

A simple Python application that fetches real-time weather information for any city using the OpenWeatherMap API.

## 📌 Features

- 🌍 Search weather by city name
- 🌡️ Displays current temperature in Celsius
- 💧 Shows humidity percentage
- ⚡ Uses OpenWeatherMap API for live weather data
- ❌ Handles invalid city names with error messages

## 🛠️ Technologies Used

- Python 3
- Requests Library
- OpenWeatherMap API

## 📂 Project Structure

```
Weather-App/
│── weather.py
│── README.md
```

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/weather-app.git
cd weather-app
```

### 2. Install Required Package

```bash
pip install requests
```

### 3. Get an API Key

Create a free account at OpenWeatherMap and generate an API key.

Replace the API key in the code:

```python
API = "YOUR_API_KEY"
```

## ▶️ Run the Program

```bash
python weather.py
```

Example:

```
Enter city name: Chennai

Weather Information
City: Chennai
Temperature: 31.4 °C
Humidity: 68 %
```

## 📸 Sample Output

```
Enter city name: London

Status Code: 200

Weather Information
City: London
Temperature: 18.2 °C
Humidity: 74 %
```

## ❗ Error Example

```
Enter city name: abcxyz

Status Code: 404
Error: city not found
```

## 📖 API Used

OpenWeatherMap Current Weather API

https://openweathermap.org/current

## 🔮 Future Improvements

- Display weather description
- Show wind speed
- Display pressure
- Sunrise and sunset timing
- GUI using Tkinter
- Weather icons
- 5-day weather forecast

## 👨‍💻 Author

**Muhammad Ashik**

If you found this project useful, don't forget to ⭐ star the repository.

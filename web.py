import requests

API =  "380ef55f19dbe1c0cfe74b866ded84da"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric"

rsp = requests.get(url)
data = rsp.json()

print("Status Code:", rsp.status_code)
print("Response:", data)

if rsp.status_code == 200:
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]

    print("\nWeather Information")
    print("City:", city)
    print("Temperature:", temp, "°C")
    print("Humidity:", humidity, "%")
else:
    print("Error:", data["message"])

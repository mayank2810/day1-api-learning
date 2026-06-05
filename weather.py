import requests

API_KEY = "63cf5faab21b230d85ebf1409f5c5271"
print(len(API_KEY))
city = input("Enter City Name : ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

print(url)

response = requests.get(url)

data = response.json()

print(data)

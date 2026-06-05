import requests
response = requests.get("https://api.github.com")
print("Status Code: ",response.status_code)

data = response.json()

print("\n Current User URL:")
print(data["current_user_url"])

student = {
    "name": "Mayank",
    "age": 20,
    "college": "VVP"
}
print(student)
print(student["name"])
print(student["college"])
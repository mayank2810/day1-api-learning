import requests
pokemon = input("Enter Pokemon Name: ")

url = f"https://pokeapi.co/api/v2/pokemon/{pokemon}"

response = requests.get(url)

print("Status Code: ", response.status_code)

data = response.json()

print("Name: ",data["name"])
print("Height: ",data["height"])
print("Weight: ",data["weight"])
#print(data)
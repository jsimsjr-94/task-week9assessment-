#Use the template below to get started
import requests

url = 'https://api.nationalize.io/?name=nathaniel'
response = requests.get('name')

if response.status_code == 'ok':
data = response.json()
else:
print(f"Error code: {'error code'}")
name = data["index of name"]
print(name)
import requests

url = "http://127.0.0.1:5000/simulate"

data = {
    "attack": "jump",
    "ship_id": 367047270,
    "attack_index":100
}

response = requests.post(url, json=data)

print(response.json())
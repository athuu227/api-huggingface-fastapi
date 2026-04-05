import requests

url = "http://127.0.0.1:8000/predict"

data = {
    "text": "I hate this service, it is terrible"
}

response = requests.post(url, json=data)

print("Status code:", response.status_code)
print("Response:", response.json())
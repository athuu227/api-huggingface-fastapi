import requests

url = "http://127.0.0.1:8000/predict"

test_cases = [
    {"text": "I love this movie"},
    {"text": "I hate this service, it is terrible"}
]

for case in test_cases:
    response = requests.post(url, json=case)

    print("Input:", case["text"])
    print("Status code:", response.status_code)
    print("Response:", response.json())
    print("-" * 50)
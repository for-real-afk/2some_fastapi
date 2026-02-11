import requests

url = "http://127.0.0.1:8000/two-sum"
payload = {
    "nums": [2, 7, 11, 15],
    "target": 9
}

response = requests.post(url, json=payload)
print(f"Status Code: {response.status_code}")
print(f"Response: {response.json()}")
import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "Length": 210,
    "Hydrophobicity": 0.45,
    "Molecular_Weight": 23,
    "pI": 6.5
}

response = requests.post(url, json=data)

print(response.json())
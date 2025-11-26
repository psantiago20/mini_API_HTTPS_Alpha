import requests

response = requests.get(
    "https://localhost:4443",
    verify="cert.pem"
)

print(response.json())

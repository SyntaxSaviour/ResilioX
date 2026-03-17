import requests

url = "http://127.0.0.1:8000/data/current"

response = requests.get(url)
data = response.json()

for zone in data:
    print(zone["zone"], zone["rainfall"], zone["traffic_density"])
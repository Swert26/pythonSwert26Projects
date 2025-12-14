import requests

params = {
    "min": 2,
    "max": 5
}

res = requests.get("http://localhost:145/api/random", params=params)
data = res.json()
print(data)
#try:
#    print(f"Title: {data["Title"]}")
#    print(f"Result: {data["Content"]["result"]}")
#except:
#    print(data["error"])
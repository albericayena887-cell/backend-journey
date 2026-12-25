import requests

payload = {"show_env": 3, "count": 34, "page": 2}

r = requests.get("https://httpbin.org/get", params=payload)
print(f"status = {r.status_code}" )
print(f"la forme = {r.text}")
print(f"Le lien = {r.url}")
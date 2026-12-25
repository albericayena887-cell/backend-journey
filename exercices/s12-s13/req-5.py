import requests

r = requests.get("https://httpbin.org/basic-auth/roussel/12345", auth=("roussel", "12345"))
print(f"status = {r.status_code}" )
print(f"la forme = \n{r.text}")
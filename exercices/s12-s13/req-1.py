import requests

reponse = requests.get("http://localhost:8000")

print("Code de statut :", reponse.status_code)
print("En-têtes :", reponse.headers["Content-Type"])
print("Contenu (début) :", reponse.text[:200])

"""

ode de statut : 200
En-têtes : text/html; charset=utf-8
Contenu (début) : <!DOCTYPE HTML>
<html lang="en">
<head>
<meta charset="utf-8">
<style type="text/css">
:root {
color-scheme: light dark;
}
</style>
<title>Directory listing for /</title>
</head>
<body>
<h1>Directory



"""

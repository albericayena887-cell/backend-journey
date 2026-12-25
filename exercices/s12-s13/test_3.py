import requests
from bs4 import BeautifulSoup

with open("index.html") as file:
    soup = BeautifulSoup(file, "lxml")


match = soup.nav.a.text
print(match)


#print(soup.prettify())    
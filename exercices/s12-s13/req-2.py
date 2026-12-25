import requests

#r = requests.get("https://xkcd.com/353/")
#print(r.text)
#print(dir(r))

r = requests.get("https://imgs.xkcd.com/comics/python.png")
with open("fileName.png", "wb") as im:   # jpeg/jpg ou png
    im.write(r.content)
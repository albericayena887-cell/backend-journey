import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# 1. On indique le chemin exact vers votre fichier chromedriver.exe
service = Service(r"C:\chromedriver-win64\chromedriver.exe")

# 2. On lance le navigateur Chrome piloté par Python
driver = webdriver.Chrome(service=service)

# 3. On ouvre un site web
driver.get("https://google.com")

print("Title:", driver.title)
print("Current URL:", driver.current_url)


# 4. On attend 5 secondes pour avoir le temps de voir la page ouverte
time.sleep(5)

# 5. On ferme proprement le navigateur et ChromeDriver
driver.quit()

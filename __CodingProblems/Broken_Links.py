from selenium import webdriver
from selenium.webdriver.common.by import By
import requests

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)

driver.get("https://www.amazon.in/")

links = driver.find_elements(By.TAG_NAME,"a")

for link in links:
    url = link.get_attribute("href")
    if url is None or url == "":
        continue
    try:
        response = requests.get(url,timeout=5)
        if response.status_code <= 400:
            print(url,response.status_code)

    except Exception as e:
        print(e)
driver.close()
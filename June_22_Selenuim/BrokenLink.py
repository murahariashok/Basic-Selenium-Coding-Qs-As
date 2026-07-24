import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")
driver.maximize_window()

links = driver.find_elements(By.TAG_NAME, "a")

broken_count = 0

for link in links:
    url = link.get_attribute("href")

    if url is None or url == "":
        continue

    try:
        response = requests.head(url, timeout=5)

        if response.status_code >= 400:
            print(f"Broken Link: {url} --> {response.status_code}")
            broken_count += 1

    except Exception:
        print(f"Invalid URL: {url}")
        broken_count += 1

print("Total Broken Links:", broken_count)

driver.quit()
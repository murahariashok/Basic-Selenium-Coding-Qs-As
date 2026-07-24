
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")
driver.maximize_window()
driver.implicitly_wait(10)

links = driver.find_elements(By.TAG_NAME,"a")
print(len(links))
count =0
countN=0
for link in links:
    url = link.get_attribute("href")
    # print(url)

    if url is None or url == "":
        continue

    try:
         respons= requests.get(url,timeout=5)
         if respons.status_code >=400 :
             count+=1
             print(url, respons.status_code)
    except:
        countN+=1

print(f'total br0ken linkes is {count}')



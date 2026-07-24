import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# driver = webdriver.Chrome()
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# driver.implicitly_wait(10)
# #application commands
# #title,current_url,page_source
# print(driver.title)
# print(driver.current_url)
# print(driver.page_source)

#conditional commands
#is_enabled,is_dispalyed,is_selected

driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")
driver.maximize_window()
driver.implicitly_wait(10)
enable = driver.find_element(By.ID,"twotabsearchtextbox")

print(enable.is_enabled())

print(enable.is_displayed())
time.sleep(3)
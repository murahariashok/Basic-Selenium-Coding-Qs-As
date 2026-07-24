import time

from selenium import  webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
time.sleep(5)
# username=driver.find_element(By.XPATH,"//input[@name='username']")
# password=driver.find_element(By.XPATH,'//input[@type="password"]')
# login = driver.find_element(By.XPATH,'//button[@type="submit"]')

# driver.find_element(By.NAME,"username").send_keys("Admin")
# driver.find_element(By.NAME,'password').send_keys("admin123")
# driver.find_element(By.XPATH,'//button[@type="submit"]').click()

username=driver.find_element(By.XPATH,"//input[@name='username']")
password=driver.find_element(By.XPATH,'//input[@type="password"]')
login = driver.find_element(By.XPATH,'//button[@type="submit"]')
username.send_keys("Admin")
password.send_keys("admin123")
login.click()
#print the title
print(driver.title)
title = driver.title

if title == "OrangeHRM":
    print("Login is successful")

else:
    print("Login is not successful")


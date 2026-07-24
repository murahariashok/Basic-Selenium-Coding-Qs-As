from selenium import webdriver
from selenium.webdriver.common.by import By
driver= webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
driver.implicitly_wait(10)

driver.find_element(By.NAME,"username").send_keys("Admin")
driver.find_element(By.NAME,"password").send_keys("admin123")
driver.find_element(By.XPATH," //button[@type='submit']")

expected_title = "OrangeHRM"
actual_title = driver.title

if actual_title == expected_title:
    print("Login was successful")
else:
    print("Login was not successful")

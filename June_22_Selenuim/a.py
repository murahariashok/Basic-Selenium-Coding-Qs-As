import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver =webdriver.Chrome()
driver.get('https://demo.automationtesting.in/Alerts.html')
# driver.navigate().to('https://demo.automationtesting.in/Register.html')
driver.maximize_window()
#accept
driver.find_element(By.XPATH,'//a[@class="analystic"]').click()
driver.find_element(By.XPATH,'//button[@onclick="alertbox()"]').click()
time.sleep(3)
alert=driver.switch_to.alert
alert.accept()
time.sleep(5)
#dissmised()
driver.find_element(By.XPATH,'//a[@href="#CancelTab"]').click()
driver.find_element(By.XPATH,'//button[@onclick="confirmbox()"]').click()
alert.dismiss()
time.sleep(5)

driver.find_element(By.XPATH,'//a[@href="#Textbox"]').click()
driver.find_element(By.XPATH,'//button[@onclick="promptbox()"]').click()
alert.send_keys("Automation testing")
time.sleep(5)
alert.accept()
time.sleep(5)

import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://admin-demo.nopcommerce.com/login")
driver.maximize_window()
driver.implicitly_wait(10)
# driver.find_element(By.XPATH,'//input[@type="email"]').clear()
# time.sleep(2)
# driver.find_element(By.XPATH,'//input[@type="email"]').send_keys("admin@yourstore.com")
# time.sleep(2)
username= driver.find_element(By.XPATH,'//input[@type="email"]')
password =driver.find_element(By.XPATH,'//input[@type="password"]')
checkBox =driver.find_element(By.NAME,'RememberMe')
login =driver.find_element(By.XPATH,'//button[@type="submit"]')

username.clear()
username.send_keys("admin@yourstore.com")
password.clear()
password.send_keys("admin")
checkBox.click()
login.click()

#check the login successful or not

actual ='Dashboard / nopCommerce administration'
expected = driver.title

totaltittle = driver.find_elements(By.TAG_NAME,"title")
print(len(totaltittle))
print(totaltittle.text)
# for i in totaltittle:
#     print(i)
    # if actual == i:
    #     print("Login is successful")
    # else:
    #     print("Login is not successful")





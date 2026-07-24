import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()

# #open specific URL
# driver.get("https://rahulshettyacademy.com/AutomationPractice/")
#
# #click the home bage
# driver.find_element(By.XPATH, "//button[text()='Home']").click()

#Login OrangeHRM

# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# #maximize the window
# driver.maximize_window()
# #add the implicit wiait
# driver.implicitly_wait(10)
#
# driver.find_element(By.XPATH," //input[@placeholder='Username']").send_keys("Admin")
# driver.find_element(By.XPATH,"//input[@placeholder='Password']").send_keys("admin123")
# driver.find_element(By.XPATH,"//button[@type='submit']").click()


# title of the page , current url and page source
# print(driver.title)
# print(driver.current_url)
# print(driver.page_source)

#aasser checking
# Actual = driver.title
# expceted = "OrangeHRM"
#
# assert Actual ==  expceted
# print("login Sucessful")

#open specific URL
# driver.get("https://practice.expandtesting.com/dropdown/")
# driver.maximize_window()
#
# driver.implicitly_wait(10)
# #select class
# element = driver.find_element(By.XPATH,'//select[@id="country"]')
# drop = Select(element)

#select by visival text and index and value

# drop.select_by_visible_text("Bhutan")
# time.sleep(3)
# drop.select_by_value("CA")
# time.sleep(3)
# drop.select_by_index(5)

# print(len(drop.options))
#
# for i in drop.options:
#     print(i.text)

#alearts in python
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

driver.maximize_window()

driver.implicitly_wait(10)

#accept
# driver.find_element(By.XPATH,"//input[@id='alertbtn']").click()
# alert = driver.switch_to.alert
# alert.accept()
# time.sleep(3)

#dismmiss
# time.sleep(3)
# driver.find_element(By.XPATH,"//input[@id='confirmbtn']").click()
# alert = driver.switch_to.alert
# alert.dismiss()

#sendtext to box

driver.find_element(By.XPATH,'//a[@href="#Textbox"]').click()
driver.find_element(By.XPATH,'//button[@onclick="promptbox()"]').click()
alert = driver.switch_to.alert
alert.send_keys("")
time.sleep(2)
alert.send_keys('ashok kumar')
alert.accept()
time.sleep(3)














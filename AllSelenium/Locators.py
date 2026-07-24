import time

from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

#Locator ID

# driver.find_element(By.ID,"name").send_keys("Hello World")
# time.sleep(3)
# driver.close()

#Locator NAME
# driver.find_element(By.NAME,"")
# time.sleep(3)
# driver.close()


#Locator CLASSName
# driver.find_element(By.CLASS_NAME,"form-control").send_keys("Hello World")
# time.sleep(3)
# driver.close()

#Locator LinkText
# driver.find_element(By.LINK_TEXT,"Submit").click()
# time.sleep(3)
# driver.close()

#Locator XPath
driver.find_element(By.XPATH,"//input[@id ='name']").send_keys("Hello World")

driver.find_element(By.XPATH,"//input[@class='form-control' and @id='email']").send_keys("Hello World")

driver.find_element(By.XPATH,"//input[contains(@id,'phone')]").send_keys("9640284195")
time.sleep(3)
driver.close()

"""
/html/body/div/input

# Relative XPath
//input[@id='username']

# Contains
//input[contains(@id,'user')]

# Starts-With
//input[starts-with(@id,'user')]

# Text
//button[text()='Login']

# Following
//label[text()='Username']/following::input

# Parent
//input[@id='username']/parent::div

# Ancestor
//input[@id='username']/ancestor::form

# ID
#username

# Class
.login

# Attribute
input[name='username']

# Multiple Attributes
input[type='text'][name='username']

"""

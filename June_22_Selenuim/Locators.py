#Locators are used to identify the web element in webpage
#ID
#NAME
#CLASS
#TAG
#LINKTEXT
#PARCTIALLINKTEXT
#CSS SELECTOR
#XPATH
#https://tutorialsninja.com/demo/index.php?route=account/login
#https://omayo.blogspot.com/
import time

from selenium  import webdriver
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("https://omayo.blogspot.com/")
driver.maximize_window()
time.sleep(5)
driver.minimize_window()
time.sleep(5)
driver.maximize_window()

#ID
driver.find_element(By.ID,"but2").click()
time.sleep(10)

#Name
driver.find_element(By.NAME,"")

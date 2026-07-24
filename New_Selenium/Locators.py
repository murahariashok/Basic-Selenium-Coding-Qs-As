import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")

driver.maximize_window()
driver.implicitly_wait(10)
#ID , NAME , CLASSNAME, TAGNAME , LINKETEXT , PARCIALLINKTEXT , CSS SELECTOR , XPATH

#ID
# driver.find_element(By.ID,"twotabsearchtextbox").clear()
# driver.find_element(By.ID,"twotabsearchtextbox").send_keys("Asus Laptop")
# driver.find_element(By.ID,"nav-search-submit-button").click()
# time.sleep(2)

#Name
# driver.find_element(By.NAME,"field-keywords").clear()
# driver.find_element(By.NAME,"field-keywords").send_keys("Asus Laptop")
# driver.find_element(By.ID,"nav-search-submit-button").click()
# time.sleep(2)

#CLASSNAME
# driver.find_element(By.NAME,"nav-input nav-progressive-attribute").clear()
# driver.find_element(By.NAME,"nav-input nav-progressive-attribute").send_keys("Asus Laptop")
# driver.find_element(By.ID,"nav-search-submit-button").click()
# time.sleep(2)

#LinkTEXT
# driver.find_element(By.LINK_TEXT,"Customer Service").click()
# driver.find_element(By.LINK_TEXT,"Sale Events").click()
# time.sleep(2)

#Parciallinktext

# driver.find_element(By.PARTIAL_LINK_TEXT,"Customer ").click()
# driver.find_element(By.PARTIAL_LINK_TEXT,"Sale ").click()
# time.sleep(2)

#CSS SELECTOR
#ID
# driver.find_element(By.CSS_SELECTOR,"input#twotabsearchtextbox").send_keys("Asus Laptop")
# driver.find_element(By.CSS_SELECTOR,"input#nav-search-submit-button").click()
# time.sleep(2)

#CLASS
# driver.find_element(By.CSS_SELECTOR,"input#twotabsearchtextbox").send_keys("Asus Laptop")
# driver.find_element(By.CSS_SELECTOR,"input#nav-search-submit-button").click()
# time.sleep(2)

'''
input#id
input.classname
input[attribute=value]
input.vlaueofclass[attribute=value]
'''
# driver.find_element(By.CSS_SELECTOR,'input[type="text"]').send_keys("Asus Laptop")
# driver.find_element(By.CSS_SELECTOR,'input[type="submit"]').click()
# time.sleep(2)

# driver.find_element(By.CSS_SELECTOR,'input.nav-input[type="text"]').send_keys("Asus Laptop")
# driver.find_element(By.CSS_SELECTOR,'input.nav-input[type="submit"]').click()
# time.sleep(2)


#XPATH
'''
//tagname[@id="value"]
//input[@id="twotabsearchtextbox"]
//input[@name="field-keywords"]
//input[@type="text"]

Or operator
//input[@id="twotabsearchtextbox" or @name="field-keywords"]
//input[@type="text" or @id="twotabsearchtextbox"]

and operator
//input[@id="twotabsearchtextbox" and @name="field-keywords"]
//input[@type="text" and @id="twotabsearchtextbox"]

contains()
//*[contains(@id,'st')]
//*[starts-with(@id,'st']

text() function mostly anger tag a

//a[text()='women']

'''

driver.find_element(By.XPATH,"//a[text()='Customer Service']").click()
driver.find_element(By.XPATH,"//a[text()='Sale Events']").click()
time.sleep(2)
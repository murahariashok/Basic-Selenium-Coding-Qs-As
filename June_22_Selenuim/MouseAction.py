import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://www.amazon.in/")
driver.maximize_window()
driver.implicitly_wait(10)

acclink =driver.find_element(By.XPATH,'//*[@id="nav-link-accountList"]/a')
wishlist =driver.find_element(By.XPATH,'//*[@id="nav-al-wishlist"]/ul/li[1]/a/span')

#moushover move_to_element(element)
action = ActionChains(driver)
action.move_to_element(acclink).move_to_element(wishlist).click().perform()
time.sleep(5)

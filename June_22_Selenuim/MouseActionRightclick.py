import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
driver.maximize_window()
driver.implicitly_wait(10)

right  = driver.find_element(By.XPATH,'/html/body/div/section/div/div/div/p/span')
action = ActionChains(driver)
action.context_click(right).perform()
time.sleep(5)
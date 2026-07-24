from datetime import time

from selenium import webdriver
from selenium.webdriver.common.by import By




driver = webdriver.Chrome()
driver.get("https://practice.expandtesting.com/dropdown")
driver.maximize_window()

element = driver.find_element(By.XPATH,'//select[@id="country"]')


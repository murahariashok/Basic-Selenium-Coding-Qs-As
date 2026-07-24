
from selenium import webdriver

driver =  webdriver.Chrome()

driver.get("https://testautomationpractice.blogspot.com/")

#maximize the window

driver.maximize_window()

#title of the wen page
print(driver.title)
#url of teh current web page
print(driver.current_url)

#current webpage soucecode
print(driver.page_source)

driver.close()
driver.quit()
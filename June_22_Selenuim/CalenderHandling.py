import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://jqueryui.com/datepicker/")
driver.maximize_window()
driver.implicitly_wait(10)

#switch the frame
driver.switch_to.frame(0)

#add the date manually 06/04/2026

# driver.find_element(By.XPATH,'//*[@id="datepicker"]').send_keys("06/07/1998")

year = "2025"
month = "July"
date = "06"
driver.find_element(By.XPATH,'//*[@id="datepicker"]').click()


while True:
    mon = driver.find_element(By.XPATH, '//*[@class="ui-datepicker-month"]').text
    yer = driver.find_element(By.XPATH, '//*[@class="ui-datepicker-year"]').text
    if mon == month and yer == year:
        break;
    else:
        driver.find_element(By.XPATH,'//*[@id="ui-datepicker-div"]/div/a[1]/span').click()



dates = driver.find_elements(By.XPATH,'//*[@id="ui-datepicker-div"]//table/tbody/tr/td/a')
for ele in dates:
    if ele.text == date:
        ele.click()
        break

time.sleep(10)
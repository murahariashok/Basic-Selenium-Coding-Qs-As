import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.hyrtutorials.com/p/html-dropdown-elements-practice.html")
time.sleep(3)

# ele = driver.find_element(By.ID,"course")
# sclDrop = Select(ele)
# sclDrop.select_by_visible_text("Python")
# time.sleep(3)
# sclDrop.select_by_index(1)
# time.sleep(3)
# sclDrop.select_by_value("js")
# time.sleep(3)
# for opt in sclDrop.options:
#     print(opt.text)
# firstscl = sclDrop.first_selected_option
# print(firstscl.text)

ele = driver.find_element(By.ID,"ide")
sclDrop = Select(ele)

for i in sclDrop.options:
    print(i.text)


sclDrop.select_by_value("ij")
time.sleep(3)
sclDrop.select_by_index(0)
time.sleep(3)
sclDrop.select_by_visible_text("NetBeans")
time.sleep(3)
sclDrop.deselect_by_visible_text("NetBeans")

sclopt = sclDrop.all_selected_options

for i in sclopt:
    print("all selected options : ",i.text)

driver.close()
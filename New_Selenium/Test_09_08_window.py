import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


# driver = webdriver.Chrome()
# driver.get("https://demo.automationtesting.in/Windows.html")
# driver.maximize_window()
# time.sleep(3)
#
# driver.find_element(By.XPATH,'//*[@id="Tabbed"]/a/button').click()
# time.sleep(5)
#
# parent = driver.current_window_handle  #parent window
#
# windows = driver.window_handles # list of windows
#
# for handle in windows:
#     driver.switch_to.window(handle)
#     print(driver.title)
#     if (driver.title == "Selenium"):
#         driver.close()
#
# time.sleep(5)

driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Windows.html")
driver.maximize_window()
time.sleep(3)
parent_window = driver.current_window_handle

driver.find_element(By.XPATH,'//*[@id="Tabbed"]/a/button').click() #click the new window open
time.sleep(2)  #now its 2 windows are open

for wind in driver.window_handles: #2 WINDOWS open
    if wind != parent_window:  #equl kakapothe
        driver.switch_to.window(wind) #2nd window open avvuthundi
        break  #loop stop chesthundi open ienaka
print(driver.title)
driver.find_element(By.XPATH,'//*[@id="announcement-banner"]/div/div/div/h4/a').click()
print(driver.title) #only link click not changed the window
time.sleep(5)

second_window = driver.current_window_handle #secondwindow
all_windows = driver.window_handles

for  wind_all in all_windows:
    if wind_all != second_window and wind_all != parent_window:
        third_window = wind_all
        driver.switch_to.window(wind_all)
        break
print(driver.title)

driver.switch_to.window(second_window)
driver.close()

driver.switch_to.window(parent_window)
print(driver.title)
time.sleep(3)



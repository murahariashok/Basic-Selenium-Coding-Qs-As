


from selenium import webdriver

#chrome
# driver = webdriver.Chrome()

#Firefox()
# driver = webdriver.Firefox()

#Edge()
# driver = webdriver.Edge()

#safari()
# driver = webdriver.Safari() mention browser path
#opn specific url
# driver.get("https://testautomationpractice.blogspot.com/")


dvr = input("Enter the Browser Name: ")

if dvr.lower() == "chrome":
    driver = webdriver.Chrome()
elif dvr.lower() == "firfox":
    driver = webdriver.Firefox()
elif dvr.lower() == "Edge":
    driver = webdriver.Edge()
else:
    print("invalid browser name")

driver.get("https://testautomationpractice.blogspot.com/")
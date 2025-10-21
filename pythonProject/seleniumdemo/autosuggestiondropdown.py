import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/AutoComplete.html")
driver.maximize_window()
time.sleep(3)
driver.find_element(By.CLASS_NAME, "dropdown-toggle")
time.sleep(3)
switchdropdown = driver.find_elements(By.XPATH, "//a[text() = 'SwitchTo']/following-sibling::ul[@class = 'dropdown-menu']//li//a")
print(len(switchdropdown))


for i in switchdropdown:
    if i.text == "Windows":
        i.click()
        break
# print(driver.find_elements(By.XPATH, "//a[text() = 'SwitchTo']/following-sibling::ul[@class = 'dropdown-menu']//li//a").getattribute("value"))


time.sleep(10)


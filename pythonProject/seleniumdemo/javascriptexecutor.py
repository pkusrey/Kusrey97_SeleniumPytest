import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

# perform scroll action

driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")
# scroll till the element is visible
# driver.execute_script("argument[0].scrollIntoView();", element)
time.sleep(8)
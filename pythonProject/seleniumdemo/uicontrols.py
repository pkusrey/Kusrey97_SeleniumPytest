import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(3)
checkboxes = driver.find_elements(By.XPATH, "//div[@id = 'checkbox-example']//input[@type='checkbox']")
try:


    for checkbox in checkboxes:
        # checkbox.click()
        # print("Clicked :", checkbox.get_attribute("value"))
        if checkbox.get_attribute("value") == "option2":
            # checkbox.click()
            reason1 = "checkbox is not selected"
            assert checkbox.is_selected() , reason1
            break
except Exception as e:
    for checkbox in checkboxes:
        if checkbox.get_attribute("value") == "option2":
            checkbox.click()
            reason1 = "checkbox is not selected"
            assert checkbox.is_selected(), reason1
            break




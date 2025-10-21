import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
time.sleep(3)
radiobuttons = driver.find_elements(By.XPATH, "//div[@id='radio-btn-example']/fieldset/label/child::input[@class='radioButton']")

try:
    for radiobtn in radiobuttons:
        # radiobtn.click()
        if radiobtn.get_attribute("value") == "radio1":
            radiobtn.click()
            reason1 = "radio button is not enabled"
            assert radiobtn.is_enabled() , reason1

            break
except Exception as e:
    print(f"Error :- {e}")






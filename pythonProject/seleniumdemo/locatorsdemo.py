from selenium import webdriver
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
time.sleep(5)
driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Piyush Kusrey")
driver.find_element(By.NAME, "email").send_keys("pkusrey1@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("piyush123")
time.sleep(3)
driver.find_element(By.ID, "exampleCheck1").click()
time.sleep(3)
# static dropdown
dropdown = Select(driver.find_element(By.XPATH, "//select[@id='exampleFormControlSelect1']"))
dropdown.select_by_index(1)
# dropdown.select_by_visible_text("Female")
# dropdown.select_by_value("")
driver.find_element(By.XPATH, "//input[@type='submit']").click()
time.sleep(3)
alertMsg = driver.find_element(By.XPATH,"//div[@class='alert alert-success alert-dismissible']").text
time.sleep(3)
try:
    assert "Success! The Form has been submitted" in alertMsg
    print(f"{alertMsg}, Success message is displayed")

except Exception as e:
    print(f"Error :- {e} Success message is not displayed")



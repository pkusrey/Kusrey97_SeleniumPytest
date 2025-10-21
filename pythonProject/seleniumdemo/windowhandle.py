import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/windows")
driver.maximize_window()
driver.implicitly_wait(8)
driver.find_element(By.LINK_TEXT, "Click Here").click()
parent = driver.current_window_handle
for handles in driver.window_handles:
    driver.switch_to.window(handles)
    if "New Window" in driver.title:
        print("Switched to : ", driver.title)
        inputtext = driver.find_element(By.XPATH, "//h3[text() = 'New Window']").text
        assert "New Window" == inputtext
        print("Body text displayed : ", inputtext)
        break
driver.close()
time.sleep(5)
driver.switch_to.window(parent)
time.sleep(10)






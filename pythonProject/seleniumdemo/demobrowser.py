import time

from selenium import webdriver


driver = webdriver.Chrome()
driver.get("https://www.google.com")
driver.maximize_window()
time.sleep(5)
print(driver.title)
print(driver.current_url)
driver.quit()

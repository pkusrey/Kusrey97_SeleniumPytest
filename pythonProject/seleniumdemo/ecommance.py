import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()
# driver.implicitly_wait(5)

searchinput = driver.find_element(By.XPATH, "//input[@class='search-keyword']").send_keys("ber")
cards = driver.find_elements(By.XPATH, "//div[@class='products']/div")
time.sleep(5)
count = len(cards)
assert count>0

expecteditemlist = ["Cucumber - 1 Kg" , "Raspberry - 1/4 Kg" , "Strawberry - 1/4 Kg"]
# actualitemlist = driver.find_elements(By.XPATH, "//div[@class='product']/h4[@class='product-name']")product-name
actualItemList = driver.find_elements(By.XPATH, "//div[@class='product']/h4[@class='product-name']")
element = []
for item in actualItemList:
    # print(item.text)
    element.append(item.text)
print(element)

reason3 = "List is not matching"
assert element == expecteditemlist , reason3

# for card in cards:
#     button = WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, "//button[text() = 'ADD TO CART']")))
#     button.click()
#
# driver.find_element(By.XPATH , "//a[@class='cart-icon']").click()
# driver.find_element(By.XPATH, "//button[text() = 'PROCEED TO CHECKOUT']").click()
#
# driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
# driver.find_element(By.CSS_SELECTOR , ".promoBtn").click()
# promocodetext = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//span[@class='promoInfo']")))
#
# reason2 = "promo code success message is not displayed"
# assert promocodetext.is_displayed()
# print(promocodetext.text)
#
# Totalprice = driver.find_elements(By.XPATH, "//table[@class='cartTable']//tbody//td[5]")
# print(len((Totalprice)))
#
# sum = 0
# for price in Totalprice:
#     sum = sum+int(price.text)
# print(sum)
#
# expectedprice = int(driver.find_element(By.XPATH, "//span[@class='totAm']").text)
# assert expectedprice == sum




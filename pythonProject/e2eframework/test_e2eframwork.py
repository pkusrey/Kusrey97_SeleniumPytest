import os
import sys

from PageObjects.Checkout_Confirmation import CheckoutConfirmation
# from PracticeQuestions.sortlist import data
from Common.commom import Common

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

from PageObjects.Login import LoginPage
from e2eframework.conftest import browser_instance

# @pytest.mark.usefixtures("browser_instance")
# class Test_Example:

# @pytest.mark.parametrize("test_data_list", data)
def test_framework(browser_instance):
        driver = browser_instance

        # ProductName = None
        loginpage = LoginPage(driver)
        LoginPage.getTitle()
        shopepage = loginpage.login()
        shopepage.add_product_to_cart("Samsung Note 8")
        shopepage.go_to_checkout()
        checkoutconfirmation = CheckoutConfirmation(driver)
        checkoutconfirmation.checkout()
        checkoutconfirmation.enter_delivery_address("india")
        checkoutconfirmation.validate_order()


        # driver = webdriver.Chrome()
        # driver.get("https://rahulshettyacademy.com/angularpractice/")
        # driver.maximize_window()

        # driver.find_element(By.LINK_TEXT, "Shop").click()
        # time.sleep(5)
        # Pageurl = driver.current_url
        # Actualurl = "https://rahulshettyacademy.com/angularpractice/shop"
        # assert Pageurl == Actualurl
        #
        # cards = driver.find_elements(By.XPATH, "//app-card")
        #
        # for card in cards:
        #     name = card.find_element(By.XPATH, ".//h4[@class='card-title']").text
        #     if name == "Samsung Note 8":
        #         card.find_element(By.XPATH, ".//div/button").click()
        #         ProductName = name
        #         print("Product added to the cart", ProductName)
        #         break
        # # Make sure product was found
        # assert ProductName is not None, "Samsung Note 8 not found on page"
        #
        # WebDriverWait(driver, 10).until(
        #     EC.visibility_of_element_located((By.XPATH, "//a[contains(text(), 'Checkout')]"))).click()
        # time.sleep(5)

        # checkoutproduct = WebDriverWait(driver, 10).until(
        #     EC.visibility_of_element_located((By.XPATH, "//div[@class='media-body']/h4"))).text
        # assert ProductName == checkoutproduct, f"Expected {ProductName}, but got {checkoutproduct}"
        # print("Checkout product verified successfully:", checkoutproduct)
        #
        # WebDriverWait(driver, 10).until(
        #     EC.visibility_of_element_located((By.XPATH, "//button[contains(text() ,'Checkout')]"))).click()
        #
        # WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "country"))).send_keys("india")
        # WebDriverWait(driver, 10).until(
        #     EC.visibility_of_element_located((By.XPATH, "//div[@class='suggestions']//li//a"))).click()
        #
        # checkbox = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//label[@for='checkbox2']")))
        # checkbox.click()
        # time.sleep(5)
        # assert checkbox.is_enabled(), "I Agree checkbox is not selected"
        #
        # driver.find_element(By.XPATH, "//input[@type='submit']").click()
        # expectedconfirmationtext = "Success! Thank you! Your order will be delivered in next few weeks :-)."
        # time.sleep(5)
        # actualconfirmationtext = driver.find_element(By.XPATH, "//div[@class = 'alert alert-success alert-dismissible']").text
        #
        # assert "Success! Thank you!" in actualconfirmationtext, f"Confirmation message is not displayed correctly, Actual :- {actualconfirmationtext} , Expected :- {expectedconfirmationtext}"
        # driver.close()
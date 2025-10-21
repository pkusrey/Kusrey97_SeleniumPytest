import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from Common.commom import Common


class CheckoutConfirmation(Common):
    def __init__(self, driver):
        super().__init__(driver)
        # super().__init__(driver)
        self.driver = driver
        self.checkoutBTN = (By.XPATH, "//button[contains(text() ,'Checkout')]")
        self.country_input = (By.ID, "country")
        self.dropdown_suggestion = (By.XPATH, "//div[@class='suggestions']//li//a")
        self.checkboxoption = (By.XPATH, "//label[@for='checkbox2']")
        self.submitBTN = (By.XPATH, "//input[@type='submit']")
        self.sucessmessage = (By.XPATH, "//div[@class='alert alert-success alert-dismissible']")


    def checkout(self):

        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(*self.checkoutBTN)).click()


    def enter_delivery_address(self,country_name ):

        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(*self.country_input)).send_keys(country_name)
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(*self.dropdown_suggestion)).click()

        checkbox = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(*self.checkboxoption))
        checkbox.click()
        time.sleep(5)
        assert checkbox.is_enabled(), "I Agree checkbox is not selected"
        self.driver.find_element(*self.submitBTN).click()

    def validate_order(self):
        expectedconfirmationtext = "Success! Thank you! Your order will be delivered in next few weeks :-)."
        time.sleep(5)
        actualconfirmationtext =   self.driver.find_element(*self.sucessmessage).text


        assert "Success! Thank you!" in actualconfirmationtext, f"Confirmation message is not displayed correctly, Actual :- {actualconfirmationtext} , Expected :- {expectedconfirmationtext}"


from selenium.webdriver.common.by import By
import pytest
from selenium import webdriver

from Common.commom import Common
from PageObjects.Shop import ShopPage


class LoginPage(Common):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID , "username")
        self.password_input = (By.ID , "password")
        # self.radioBTN = (By.XPATH, "//input[@value='admin']")
        self.signinBTN = (By.ID , "signInBtn")


    def login(self):
        # The * unpacks the tuple into separate arguments.
        self.driver.find_element(*self.username_input).send_keys("rahulshettyacademy")
        self.driver.find_element(*self.password_input).send_keys("learning")
        self.driver.find_element(*self.signinBTN).click()
        shopepage = ShopPage(self.driver)
        return shopepage



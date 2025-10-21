import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from Common.commom import Common


class ShopPage(Common):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.shopBTN = (By.LINK_TEXT, "Shop")
        self.cards = (By.XPATH, "//app-card")
        self.checkoutBTN = (By.XPATH, "//a[contains(text(), 'Checkout')]")



    def add_product_to_cart(self, product_name):
        ProductName = None
        self.driver.find_element(*self.shopBTN).click()
        time.sleep(5)
        Pageurl =  self.driver.current_url
        Actualurl = "https://rahulshettyacademy.com/angularpractice/shop"
        assert Pageurl == Actualurl

        cards =  self.driver.find_elements(*self.cards)

        for card in cards:
            name = card.find_element(By.XPATH, ".//h4[@class='card-title']").text
            if name == product_name:
                card.find_element(By.XPATH, ".//div/button").click()
                ProductName = name
                print("Product added to the cart", ProductName)
                break
        # Make sure product was found
        assert ProductName is not None, "Samsung Note 8 not found on page"

    def go_to_checkout(self):

        WebDriverWait( self.driver, 10).until(
            EC.visibility_of_element_located(self.checkoutBTN)).click()

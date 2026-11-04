import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    @allure.step("Отримати список товарів у кошику")
    def get_item_names(self):
        self.wait_for_url("/cart.html")
        return [item.text for item in self.find_all(self.ITEM_NAMES)]

    @allure.step("Користувач натискає кнопку «Checkout»")
    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

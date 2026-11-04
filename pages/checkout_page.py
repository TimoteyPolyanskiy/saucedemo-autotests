import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    SUMMARY_ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    @allure.step("Користувач заповнює форму доставки: {first_name} {last_name}, {postal_code}")
    def fill_shipping_info(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    @allure.step("Користувач натискає кнопку «Continue»")
    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    @allure.step("Отримати список товарів у підсумку замовлення")
    def get_summary_item_names(self):
        self.wait_for_url("/checkout-step-two.html")
        return [item.text for item in self.find_all(self.SUMMARY_ITEM_NAMES)]

    @allure.step("Користувач натискає кнопку «Finish»")
    def click_finish(self):
        self.click(self.FINISH_BUTTON)

    @allure.step("Отримати фінальне повідомлення")
    def get_complete_message(self):
        self.wait_for_url("/checkout-complete.html")
        return self.get_text(self.COMPLETE_HEADER)

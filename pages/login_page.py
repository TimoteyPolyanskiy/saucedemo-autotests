import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.config import BASE_URL


class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Користувач відкриває сторінку входу")
    def open(self):
        self.open_url(BASE_URL)
        return self

    @allure.step("Користувач вводить логін {username}")
    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)

    @allure.step("Користувач вводить пароль")
    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)

    @allure.step("Користувач натискає кнопку «Login»")
    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    @allure.step("Користувач входить як {username}")
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    @allure.step("Отримати текст повідомлення про помилку")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

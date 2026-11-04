import allure
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import LOCKED_OUT_USER, PASSWORD, STANDARD_USER


@allure.feature("Авторизація")
@allure.story("Успішний вхід")
@allure.title("Вхід стандартного користувача відкриває каталог")
def test_successful_login(driver):
    LoginPage(driver).open().login(STANDARD_USER, PASSWORD)
    assert InventoryPage(driver).is_opened()


@allure.feature("Авторизація")
@allure.story("Відмова у вході")
@allure.title("Вхід відхилено: {username}")
@pytest.mark.parametrize("username, password, error", [
    (LOCKED_OUT_USER, PASSWORD, "Epic sadface: Sorry, this user has been locked out."),
    (STANDARD_USER, "wrong_password",
     "Epic sadface: Username and password do not match any user in this service"),
], ids=["locked_out_user", "wrong_password"])
def test_login_rejected(driver, username, password, error):
    login_page = LoginPage(driver).open()
    login_page.login(username, password)
    assert login_page.get_error_message() == error

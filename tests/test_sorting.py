import allure

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import PASSWORD, STANDARD_USER


@allure.feature("Каталог товарів")
@allure.story("Сортування")
@allure.title("Сортування за ціною від меншої до більшої")
def test_sort_by_price_low_to_high(driver):
    LoginPage(driver).open().login(STANDARD_USER, PASSWORD)
    inventory = InventoryPage(driver)
    inventory.sort_by("Price (low to high)")
    prices = inventory.get_item_prices()
    assert prices == sorted(prices)


@allure.feature("Каталог товарів")
@allure.story("Сортування")
@allure.title("Сортування за назвою від Z до A")
def test_sort_by_name_z_to_a(driver):
    LoginPage(driver).open().login(STANDARD_USER, PASSWORD)
    inventory = InventoryPage(driver)
    inventory.sort_by("Name (Z to A)")
    names = inventory.get_item_names()
    assert names == sorted(names, reverse=True)

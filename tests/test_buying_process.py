import allure

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import PASSWORD, STANDARD_USER
from utils.data_generator import random_customer

PRODUCT = "Sauce Labs Backpack"


@allure.feature("Оформлення замовлення")
@allure.story("Наскрізна покупка товару")
@allure.title("Покупка «Sauce Labs Backpack» від входу до підтвердження")
@allure.severity(allure.severity_level.CRITICAL)
def test_buying_process(driver):
    customer = random_customer()

    LoginPage(driver).open().login(STANDARD_USER, PASSWORD)

    inventory = InventoryPage(driver)
    assert inventory.is_opened()
    inventory.add_to_cart(PRODUCT)
    assert inventory.get_cart_count() == 1
    inventory.open_cart()

    cart = CartPage(driver)
    assert cart.get_item_names() == [PRODUCT]
    cart.click_checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_shipping_info(**customer)
    checkout.click_continue()
    assert checkout.get_summary_item_names() == [PRODUCT]
    checkout.click_finish()

    assert checkout.get_complete_message() == "Thank you for your order!"

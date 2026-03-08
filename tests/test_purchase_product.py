import pytest
import time
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_add_product_to_cart(driver):

    product_name = "Samsung galaxy s6"

    home = HomePage(driver)
    home.open()
    home.select_product(product_name)

    producto = ProductPage(driver)
    producto.add_to_cart()
    producto.accept_alert()

    cart = CartPage(driver)
    cart.open_cart()
    product_name_in_cart = cart.get_product_name(product_name)
    assert product_name_in_cart == product_name

def test_cart_page_loads(driver):
    home = HomePage(driver)
    home.open()

    cart = CartPage(driver)
    cart.open_cart()
    assert cart.is_cart_page_loaded()


@pytest.mark.parametrize("product_name", ["Samsung galaxy s6","Nokia lumia 1520"])

def test_purchase_product(driver, product_name):

    home = HomePage(driver)
    home.open()
    home.select_product(product_name)

    producto = ProductPage(driver)
    producto.add_to_cart()
    producto.accept_alert()

    cart = CartPage(driver)
    cart.open_cart()
    product_name_in_cart = cart.get_product_name(product_name)
    assert product_name_in_cart == product_name
    cart.click_place_order()
    cart.fill_form(
        "Carlos",
        "Ecuador",
        "Portoviejo",
        "123456",
        "March",
        "2026"
    )
    cart.click_purchase()
    message = cart.get_purchase_message()
    assert message == "Thank you for your purchase!"

def test_purchase_without_product(driver):
    home = HomePage(driver)
    home.open()

    cart = CartPage(driver)
    cart.open_cart()
    cart.click_place_order()
    time.sleep(1)
    cart.click_purchase()
    alert_text = cart.get_alert_text()
    assert alert_text == "Please fill out Name and Creditcard."
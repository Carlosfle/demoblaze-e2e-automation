from conftest import driver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    def __init__(self, driver):
        self.driver = driver

    def open_cart(self):
        cart_button = self.driver.find_element(By.ID, "cartur")
        cart_button.click()

    def get_product_name(self, product_name):
        product = self.driver.find_element(By.XPATH, f"//td[text()='{product_name}']")
        return product.text

    def click_place_order(self):
        place_order_button = self.driver.find_element(By.XPATH, "//button[text()='Place Order']")
        place_order_button.click()

    def fill_form(self, name, country, city, card, month, year):
        self.driver.find_element(By.ID, "name").send_keys(name)
        self.driver.find_element(By.ID, "country").send_keys(country)
        self.driver.find_element(By.ID, "city").send_keys(city)
        self.driver.find_element(By.ID, "card").send_keys(card)
        self.driver.find_element(By.ID, "month").send_keys(month)
        self.driver.find_element(By.ID, "year").send_keys(year)

    def click_purchase(self):
        self.driver.find_element(By.XPATH, "//button[text()='Purchase']").click()

    def get_purchase_message(self):
        wait = WebDriverWait(self.driver, 10)
        message = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".sweet-alert h2")))
        return message.text

    def is_cart_page_loaded(self):
        return "cart" in self.driver.current_url

    def get_alert_text(self):
        alert = WebDriverWait(self.driver, 10).until(EC.alert_is_present())
        text = alert.text
        alert.accept()
        return text
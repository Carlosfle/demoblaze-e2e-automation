from PycharmProjects.projects.sprint_8.practice_POM import driver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By

class HomePage:
    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("https://www.demoblaze.com")

    def select_product(self, product_name):
        product: WebElement = self.driver.find_element(By.LINK_TEXT, product_name)
        product.click()


from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class WebFormPage:

    URL = "https://www.selenium.dev/selenium/web/web-form.html"

    def __init__(self, driver):
        self.driver = driver

    # Locators
    TEXT_INPUT = (By.ID, "my-text-id")
    PASSWORD_INPUT = (By.NAME, "my-password")
    SELECT_INPUT = (By.NAME, "my-select")
    DATALIST_INPUT = (By.NAME, "my-datalist")

    CHECKBOX_1 = (By.ID, "my-check-1")
    CHECKBOX_2 = (By.ID, "my-check-2")

    RADIO_1 = (By.ID, "my-radio-1")
    RADIO_2 = (By.ID, "my-radio-2")

    # Methods
    def open(self):
        self.driver.get(self.URL)

    def enter_text(self, text):
        element = self.driver.find_element(*self.TEXT_INPUT)
        element.clear()
        element.send_keys(text)

    def enter_password(self, password):
        element = self.driver.find_element(*self.PASSWORD_INPUT)
        element.clear()
        element.send_keys(password)

    def select_option(self, index):
        element = self.driver.find_element(*self.SELECT_INPUT)
        Select(element).select_by_index(index)

    def enter_city(self, city):
        self.driver.find_element(*self.DATALIST_INPUT).send_keys(city)

    def click_checkbox_1(self):
        self.driver.find_element(*self.CHECKBOX_1).click()

    def click_checkbox_2(self):
        self.driver.find_element(*self.CHECKBOX_2).click()

    def click_radio_1(self):
        self.driver.find_element(*self.RADIO_1).click()

    def click_radio_2(self):
        self.driver.find_element(*self.RADIO_2).click()
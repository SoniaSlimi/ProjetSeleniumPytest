from pages.web_form_page import WebFormPage
from manage_data.User import UserReader
import time

reader = UserReader("/home/slimi/Desktop/ProjetSeleniumPytest/data/user.json")
users = reader.get_users()


def test_creation(driver):

    page = WebFormPage(driver)

    for user in users:

        page.open()

        page.enter_text(user.text)

        page.enter_password(user.mot_de_passe)

        page.select_option(user.index)

        page.enter_city(user.ville)

        if user.checked_checkbox:
            page.click_checkbox_1()

        elif user.default_checkbox:
            page.click_checkbox_2()

        elif user.checked_radio:
            page.click_radio_1()

        elif user.default_radio:
            page.click_radio_2()

        time.sleep(2)
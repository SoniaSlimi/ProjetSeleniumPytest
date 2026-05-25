
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import json
from manage_data.User import UserReader





reader = UserReader("/home/slimi/Desktop/ProjetSeleniumPytest/data/user.json")
users  = reader.get_users()


def test_creation_(driver):

    for user in users:

        driver.get("https://www.selenium.dev/selenium/web/web-form.html")
        time.sleep(2)

        driver.find_element(By.ID, "my-text-id").clear()
        driver.find_element(By.ID, "my-text-id").send_keys(user.text)
        time.sleep(2)

        driver.find_element(By.XPATH, "/html/body/main/div/form/div/div[1]/label[2]/input").clear()
        driver.find_element(By.XPATH, "/html/body/main/div/form/div/div[1]/label[2]/input").send_keys(user.mot_de_passe)
        time.sleep(2)

        element1 = driver.find_element(By.CSS_SELECTOR, "body > main > div > form > div > div:nth-child(2) > label:nth-child(1) > select")
        Select(element1).select_by_index(user.index)
        time.sleep(2)

        driver.find_element(By.NAME, "my-datalist").send_keys(user.ville)
        time.sleep(2)

        if user.checked_checkbox:
            driver.find_element(By.ID, "my-check-1").click()

        elif user.default_checkbox:
            driver.find_element(By.ID, "my-check-2").click()

        elif user.checked_radio:
            driver.find_element(By.ID, "my-radio-1").click()

        elif user.default_radio:
            driver.find_element(By.ID, "my-radio-2").click()

        time.sleep(2)
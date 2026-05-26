from data.locators import RegisterPageLocators, LoginPageLocators
from data.test_data import Urls
from data.generators import generate_login, generate_password, generate_name
from helpers import wait_and_click, wait_and_fill, wait_visible


class TestRegistration:
    # Тесты функциональности регистрации

    def test_successful_registration(self, driver):
        # Успешная регистрация

        driver.get(Urls.REGISTER_PAGE)

        wait_and_fill(driver, RegisterPageLocators.NAME_INPUT, generate_name())
        wait_and_fill(driver, RegisterPageLocators.EMAIL_INPUT, generate_login())
        wait_and_fill(driver, RegisterPageLocators.PASSWORD_INPUT, generate_password(8))
        wait_and_click(driver, RegisterPageLocators.REGISTER_BUTTON)

        wait_visible(driver, LoginPageLocators.LOGIN_FORM_HEADER)
        assert "/login" in driver.current_url, \
            "После регистрации не произошёл переход на страницу входа"

    def test_registration_with_short_password_shows_error(self, driver):
        # Некорректный пароль

        driver.get(Urls.REGISTER_PAGE)

        wait_and_fill(driver, RegisterPageLocators.NAME_INPUT, generate_name())
        wait_and_fill(driver, RegisterPageLocators.EMAIL_INPUT, generate_login())
        wait_and_fill(driver, RegisterPageLocators.PASSWORD_INPUT, generate_password(5))
        wait_and_click(driver, RegisterPageLocators.REGISTER_BUTTON)

        error = wait_visible(driver, RegisterPageLocators.INCORRECT_PASSWORD_ERROR)
        assert error.is_displayed(), "Сообщение ""Некорректный пароль"" не отображается"
        
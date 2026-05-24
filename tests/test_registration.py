from data.locators import RegisterPageLocators, LoginPageLocators
from data.test_data import Urls
from data.generators import generate_login, generate_name
from conftest import wait_and_click, wait_and_fill, wait_visible


class TestRegistration:
    # Тесты функциональности регистрации

    def test_successful_registration(self, driver, random_user_data):
        # Успешная регистрация

        driver.get(Urls.REGISTER_PAGE)

        wait_and_fill(driver, RegisterPageLocators.NAME_INPUT, random_user_data["name"])
        wait_and_fill(driver, RegisterPageLocators.EMAIL_INPUT, random_user_data["email"])
        wait_and_fill(driver, RegisterPageLocators.PASSWORD_INPUT, random_user_data["password"])
        wait_and_click(driver, RegisterPageLocators.REGISTER_BUTTON)

        wait_visible(driver, LoginPageLocators.LOGIN_FORM_HEADER)
        assert "/login" in driver.current_url, \
            "После регистрации не произошёл переход на страницу входа"

    def test_registration_with_short_password_shows_error(self, driver, short_password):
        # Пароль короче 6 символов должен приводить к ошибке "Некорректный пароль"

        driver.get(Urls.REGISTER_PAGE)

        wait_and_fill(driver, RegisterPageLocators.NAME_INPUT, generate_name())
        wait_and_fill(driver, RegisterPageLocators.EMAIL_INPUT, generate_login())
        wait_and_fill(driver, RegisterPageLocators.PASSWORD_INPUT, short_password)
        wait_and_click(driver, RegisterPageLocators.REGISTER_BUTTON)

        error = wait_visible(driver, RegisterPageLocators.INCORRECT_PASSWORD_ERROR)
        assert error.is_displayed(), "Сообщение ""Некорректный пароль"" не отображается"
        
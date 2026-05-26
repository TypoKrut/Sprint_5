from data.locators import (
    MainPageLocators,
    LoginPageLocators,
    RegisterPageLocators,
    ForgotPasswordPageLocators,
)
from data.test_data import Urls, TestUser
from helpers import wait_and_click, wait_and_fill, wait_visible



def login(driver, email, password):
    # Заполняет форму входа и нажимает кнопку "Войти"

    wait_and_fill(driver, LoginPageLocators.EMAIL_INPUT, email)
    wait_and_fill(driver, LoginPageLocators.PASSWORD_INPUT, password)
    wait_and_click(driver, LoginPageLocators.LOGIN_BUTTON)


class TestLogin:
    # Тесты входа в аккаунт всеми четырьмя доступными способами

    def test_login_via_main_page_button(self, driver):
        # Вход по кнопке "Войти в аккаунт" на главной странице

        driver.get(Urls.MAIN_PAGE)
        wait_and_click(driver, MainPageLocators.LOGIN_ACCOUNT_BUTTON)

        wait_visible(driver, LoginPageLocators.LOGIN_FORM_HEADER)
        login(driver, TestUser.EMAIL, TestUser.PASSWORD)

        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        assert driver.current_url.rstrip("/") == Urls.MAIN_PAGE.rstrip("/"), \
            "После входа не открылась главная страница"

    def test_login_via_personal_account_button(self, driver):
        # Вход через кнопку "Личный кабинет" в шапке

        driver.get(Urls.MAIN_PAGE)
        wait_and_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

        wait_visible(driver, LoginPageLocators.LOGIN_FORM_HEADER)
        login(driver, TestUser.EMAIL, TestUser.PASSWORD)

        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        assert driver.current_url.rstrip("/") == Urls.MAIN_PAGE.rstrip("/"), \
            "После входа не открылась главная страница"

    def test_login_via_register_form_link(self, driver):
        # Вход через ссылку "Войти" в форме регистрации

        driver.get(Urls.REGISTER_PAGE)
        
        wait_and_click(driver, RegisterPageLocators.LOGIN_LINK)

        wait_visible(driver, LoginPageLocators.LOGIN_FORM_HEADER)
        login(driver, TestUser.EMAIL, TestUser.PASSWORD)

        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        assert driver.current_url.rstrip("/") == Urls.MAIN_PAGE.rstrip("/"), \
            "После входа не открылась главная страница"

    def test_login_via_forgot_password_form_link(self, driver):
        # Вход через ссылку "Войти" в форме восстановления пароля
        
        driver.get(Urls.FORGOT_PASSWORD_PAGE)
        
        wait_and_click(driver, ForgotPasswordPageLocators.LOGIN_LINK)

        wait_visible(driver, LoginPageLocators.LOGIN_FORM_HEADER)
        login(driver, TestUser.EMAIL, TestUser.PASSWORD)

        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        assert driver.current_url.rstrip("/") == Urls.MAIN_PAGE.rstrip("/"), \
            "После входа не открылась главная страница"
        
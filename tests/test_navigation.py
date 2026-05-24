from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.locators import MainPageLocators, LoginPageLocators, AccountPageLocators
from data.test_data import Urls, TestUser
from conftest import (
    wait_and_click, wait_and_fill, wait_visible, wait_overlay_disappear, TIMEOUT,
)


def login_via_personal_account(driver):
    # Логинится через кнопку "Личный кабинет" и ждёт возврата на главную

    driver.get(Urls.MAIN_PAGE)
    wait_and_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
    wait_and_fill(driver, LoginPageLocators.EMAIL_INPUT, TestUser.EMAIL)
    wait_and_fill(driver, LoginPageLocators.PASSWORD_INPUT, TestUser.PASSWORD)
    wait_and_click(driver, LoginPageLocators.LOGIN_BUTTON)
    wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)
    wait_overlay_disappear(driver)


class TestNavigation:
    # Тесты переходов между разделами и выхода из аккаунта

    def test_go_to_personal_account_from_main(self, driver):
        # Переход в личный кабинет по клику на "Личный кабинет"

        login_via_personal_account(driver)

        wait_and_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        WebDriverWait(driver, TIMEOUT).until(EC.url_contains("/account"))

        wait_visible(driver, AccountPageLocators.PROFILE_LINK)
        assert "/account" in driver.current_url, \
            f"Ожидался URL личного кабинета, получен: {driver.current_url}"

    def test_go_to_constructor_from_account_via_constructor_button(self, driver):
        # Переход из личного кабинета в конструктор по клику на "Конструктор"

        login_via_personal_account(driver)

        wait_and_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        WebDriverWait(driver, TIMEOUT).until(EC.url_contains("/account"))
        wait_overlay_disappear(driver)                           # ← добавили

        wait_and_click(driver, MainPageLocators.CONSTRUCTOR_BUTTON)
        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)
        assert driver.current_url.rstrip("/") == Urls.MAIN_PAGE.rstrip("/"), \
            f"Ожидался URL главной, получен: {driver.current_url}"

    def test_go_to_constructor_from_account_via_logo(self, driver):
        # Переход из личного кабинета на главную по клику на логотип

        login_via_personal_account(driver)

        wait_and_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        WebDriverWait(driver, TIMEOUT).until(EC.url_contains("/account"))
        wait_overlay_disappear(driver)                           # ← добавили

        wait_and_click(driver, MainPageLocators.LOGO)
        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)
        assert driver.current_url.rstrip("/") == Urls.MAIN_PAGE.rstrip("/"), \
            f"Ожидался URL главной, получен: {driver.current_url}"

    def test_logout_from_account(self, driver):
        # Выход из аккаунта по кнопке "Выход" в личном кабинете

        login_via_personal_account(driver)

        wait_and_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        WebDriverWait(driver, TIMEOUT).until(EC.url_contains("/account"))
        wait_overlay_disappear(driver)                           # ← добавили

        wait_and_click(driver, AccountPageLocators.LOGOUT_BUTTON)
        WebDriverWait(driver, TIMEOUT).until(EC.url_contains("/login"))
        wait_visible(driver, LoginPageLocators.LOGIN_FORM_HEADER)
        
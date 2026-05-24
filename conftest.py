import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.locators import ModalOverlayLocators
from data.generators import generate_login, generate_password, generate_name

TIMEOUT = 15


@pytest.fixture()
def driver():
    # Фикстура драйвера браузера

    browser = "firefox"

    if browser == "firefox":
        driver = webdriver.Firefox(options=FirefoxOptions())
    elif browser == "chrome":
        driver = webdriver.Chrome(options=ChromeOptions())
    else:
        raise ValueError(f"Неподдерживаемый браузер: {browser}")

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture()
def random_user_data():
    # Случайные данные нового пользователя для теста регистрации

    return {
        "name": generate_name(),
        "email": generate_login(),
        "password": generate_password(8),
    }


@pytest.fixture()
def short_password():
    # Короткий (некорректный) пароль длиной менее 6 символов

    return generate_password(5)


def wait_and_click(driver, locator):
    # Ждёт появления элемента, скроллит к нему и кликает
    
    element = WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located(locator)
    )
    driver.execute_script("arguments[0].scrollIntoView();", element)
    element = WebDriverWait(driver, TIMEOUT).until(
        EC.element_to_be_clickable(locator)
    )
    element.click()


def wait_and_fill(driver, locator, text):

    element = WebDriverWait(driver, TIMEOUT).until(EC.visibility_of_element_located(locator))
    element.clear()
    element.send_keys(text)


def wait_for_active_tab(driver, expected_text):
    # Ждёт, пока в активной вкладке появится указанный текст

    from data.locators import MainPageLocators
    WebDriverWait(driver, TIMEOUT).until(
        EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, expected_text)
    )


def wait_visible(driver, locator):

    return WebDriverWait(driver, TIMEOUT).until(EC.visibility_of_element_located(locator))


def wait_overlay_disappear(driver):
    # Ждёт, пока исчезнет полупрозрачный оверлей модального окна

    
    WebDriverWait(driver, TIMEOUT).until(
        EC.invisibility_of_element_located(ModalOverlayLocators.MODAL_OVERLAY)
    )
    
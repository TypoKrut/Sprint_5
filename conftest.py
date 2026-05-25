import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions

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

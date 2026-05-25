from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.locators import MainPageLocators, ModalOverlayLocators

TIMEOUT = 15

def wait_overlay_disappear(driver):
    # Ждёт, пока исчезнет полупрозрачный оверлей модального окна
    
    WebDriverWait(driver, TIMEOUT).until(
        EC.invisibility_of_element_located(ModalOverlayLocators.MODAL_OVERLAY)
    )


def wait_and_click(driver, locator):
    # Ждёт появления элемента, скроллит к нему и кликает
    
    element = WebDriverWait(driver, TIMEOUT).until(
        EC.presence_of_element_located(locator)
    )
    driver.execute_script("arguments[0].scrollIntoView();", element)
    wait_overlay_disappear(driver)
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

    WebDriverWait(driver, TIMEOUT).until(
        EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, expected_text)
    )
    return wait_visible(driver, MainPageLocators.ACTIVE_TAB).text


def wait_visible(driver, locator):

    return WebDriverWait(driver, TIMEOUT).until(EC.visibility_of_element_located(locator))


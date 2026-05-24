from data.locators import MainPageLocators
from data.test_data import Urls
from conftest import wait_and_click, wait_visible, wait_for_active_tab


class TestConstructor:
    # Тесты раздела «Конструктор»: переходы между вкладками ингредиентов

    def test_switch_to_sauces_tab(self, driver):
        # Клик по вкладке «Соусы» делает её активной

        driver.get(Urls.MAIN_PAGE)
        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        wait_and_click(driver, MainPageLocators.TAB_SAUCES)
        wait_for_active_tab(driver, "Соусы")

        wait_visible(driver, MainPageLocators.SAUCES_SECTION_HEADER)

    def test_switch_to_fillings_tab(self, driver):
        # Клик по вкладке «Начинки» делает её активной

        driver.get(Urls.MAIN_PAGE)
        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        wait_and_click(driver, MainPageLocators.TAB_FILLINGS)
        wait_for_active_tab(driver, "Начинки")

        wait_visible(driver, MainPageLocators.FILLINGS_SECTION_HEADER)

    def test_switch_back_to_buns_tab(self, driver):
        # Возврат на вкладку «Булки» после переключения на другую

        driver.get(Urls.MAIN_PAGE)
        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        # Сначала уходим с «Булок», чтобы было что проверять

        wait_and_click(driver, MainPageLocators.TAB_SAUCES)
        wait_for_active_tab(driver, "Соусы")

        # Возвращаемся на «Булки»

        wait_and_click(driver, MainPageLocators.TAB_BUNS)
        wait_for_active_tab(driver, "Булки")

        wait_visible(driver, MainPageLocators.BUNS_SECTION_HEADER)
        
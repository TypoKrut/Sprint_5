from data.locators import MainPageLocators
from data.test_data import Urls
from helpers import wait_and_click, wait_visible, wait_for_active_tab


class TestConstructor:
    # Тесты раздела «Конструктор»: переходы между вкладками ингредиентов

    def test_switch_to_sauces_tab(self, driver):
        # Клик по вкладке «Соусы» делает её активной

        driver.get(Urls.MAIN_PAGE)
        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        wait_and_click(driver, MainPageLocators.TAB_SAUCES)
        active_tab_text = wait_for_active_tab(driver, "Соусы")

        assert "Соусы" in active_tab_text, "Вкладка ""Соусы"" не стала активной"

    def test_switch_to_fillings_tab(self, driver):
        # Клик по вкладке «Начинки» делает её активной

        driver.get(Urls.MAIN_PAGE)
        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        wait_and_click(driver, MainPageLocators.TAB_FILLINGS)
        active_tab_text = wait_for_active_tab(driver, "Начинки")

        assert "Начинки" in active_tab_text, "Вкладка ""Начинки"" не стала активной"

    def test_switch_back_to_buns_tab(self, driver):
        # Возврат на вкладку «Булки» после переключения на другую

        driver.get(Urls.MAIN_PAGE)
        wait_visible(driver, MainPageLocators.HEADER_ASSEMBLE_BURGER)

        # Сначала уходим с «Булок», чтобы было что проверять
        wait_and_click(driver, MainPageLocators.TAB_SAUCES)
        wait_for_active_tab(driver, "Соусы")

        # Возвращаемся на «Булки»
        wait_and_click(driver, MainPageLocators.TAB_BUNS)
        active_tab_text = wait_for_active_tab(driver, "Булки")

        assert "Булки" in active_tab_text, "Вкладка ""Булки"" не стала активной"
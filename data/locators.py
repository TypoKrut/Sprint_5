from selenium.webdriver.common.by import By


class MainPageLocators:
    # Локаторы главной страницы (Конструктор)

    # Кнопка "Войти в аккаунт" в центре главной страницы
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']")

    # Кнопка "Личный кабинет" в правом верхнем углу
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//p[text()='Личный Кабинет']")

    # Логотип Stellar Burgers
    LOGO = (By.XPATH, ".//div[@class='AppHeader_header__logo__2D0X2']")

    # Кнопка "Конструктор" в шапке
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']")

    # Заголовок раздела "Соберите бургер" — индикатор главной страницы
    HEADER_ASSEMBLE_BURGER = (By.XPATH, ".//h1[text()='Соберите бургер']")

    # Вкладка "Булки"
    TAB_BUNS = (By.XPATH, ".//span[text()='Булки']")

    # Вкладка "Соусы"
    TAB_SAUCES = (By.XPATH, ".//span[text()='Соусы']")

    # Вкладка "Начинки"
    TAB_FILLINGS = (By.XPATH, ".//span[text()='Начинки']")

    # Активная вкладка (содержит класс current)
    ACTIVE_TAB = (By.XPATH, ".//div[contains(@class, 'tab_tab_type_current')]")

    # Заголовок раздела "Булки" в списке ингредиентов
    BUNS_SECTION_HEADER = (By.XPATH, ".//h2[text()='Булки']")

    # Заголовок раздела "Соусы" в списке ингредиентов
    SAUCES_SECTION_HEADER = (By.XPATH, ".//h2[text()='Соусы']")

    # Заголовок раздела "Начинки" в списке ингредиентов
    FILLINGS_SECTION_HEADER = (By.XPATH, ".//h2[text()='Начинки']")


class LoginPageLocators:
    # Локаторы страницы входа /login

    # Заголовок формы "Вход"
    LOGIN_FORM_HEADER = (By.XPATH, ".//h2[text()='Вход']")

    # Поле ввода Email
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")

    # Поле ввода пароля
    PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input")

    # Кнопка "Войти"
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']")


class RegisterPageLocators:
    #Локаторы страницы регистрации /register

    # Заголовок формы "Регистрация"
    REGISTER_FORM_HEADER = (By.XPATH, ".//h2[text()='Регистрация']")

    # Поле "Имя"
    NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/following-sibling::input")

    # Поле "Email"
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")

    # Поле "Пароль"
    PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input")

    # Кнопка "Зарегистрироваться"
    REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']")

    # Ссылка "Войти" под формой регистрации
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")

    # Сообщение об ошибке "Некорректный пароль"
    INCORRECT_PASSWORD_ERROR = (By.XPATH, ".//p[text()='Некорректный пароль']")


class ForgotPasswordPageLocators:
    # Локаторы страницы восстановления пароля /forgot-password

    # Ссылка "Войти" под формой восстановления пароля

    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")


class AccountPageLocators:
    # Локаторы личного кабинета /account/profile

    # Раздел "Профиль" в боковом меню (индикатор загрузки кабинета)

    PROFILE_LINK = (By.XPATH, ".//a[text()='Профиль']")

    # Кнопка "Выход" в боковом меню
    
    LOGOUT_BUTTON = (By.XPATH, ".//button[text()='Выход']")

class ModalOverlayLocators:
    # Локаторы модального окна и его оверлея

    MODAL_OVERLAY = (By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")
    
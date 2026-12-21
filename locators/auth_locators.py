from selenium.webdriver.common.by import By


class AuthLocators:
    """Элементы форм входа и восстановления пароля."""

    LOGIN_TITLE = (By.XPATH, "//h2[normalize-space()='Вход']")
    EMAIL_INPUT = (By.CSS_SELECTOR, 'form input[type="text"]')
    PASSWORD_INPUT = (By.CSS_SELECTOR, 'form input[name="Пароль"]')
    PASSWORD_FIELD = (By.XPATH, "//input[@name='Пароль']/..")
    PASSWORD_VISIBILITY_BUTTON = (By.CSS_SELECTOR, "form .input__icon-action")
    LOGIN_BUTTON = (By.XPATH, "//form//button[normalize-space()='Войти']")
    RECOVERY_LINK = (By.XPATH, "//a[normalize-space()='Восстановить пароль']")


    ACTIVE_INPUT_CLASS = "input_status_active"

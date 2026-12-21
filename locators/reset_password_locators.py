from selenium.webdriver.common.by import By


class ResetPasswordLocators:
    """Элементы страницы ввода кода восстановления."""

    RESET_PASSWORD_BUTTON = (By.XPATH, "//button[normalize-space()='Сохранить']")

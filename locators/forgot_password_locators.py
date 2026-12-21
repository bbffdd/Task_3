from selenium.webdriver.common.by import By


class ForgotPasswordLocators:
    """Элементы страницы восстановления пароля."""

    RECOVERY_TITLE = (By.XPATH, "//h2[normalize-space()='Восстановление пароля']")
    RECOVERY_EMAIL_INPUT = (By.CSS_SELECTOR, 'form input[type="text"]')
    RECOVERY_BUTTON = (By.XPATH, "//form//button[normalize-space()='Восстановить']")

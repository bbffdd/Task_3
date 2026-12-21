from selenium.webdriver.common.by import By


class AccountLocators:
    """Элементы личного кабинета."""

    PROFILE_LINK = (By.XPATH, "//a[normalize-space()='Профиль']")
    LOGOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Выход']")

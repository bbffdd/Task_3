import allure

from locators.reset_password_locators import ResetPasswordLocators
from pages.base_page import BasePage


class ResetPasswordPage(BasePage):
    """Page Object для страницы ввода кода восстановления."""

    @allure.step("Проверить страницу ввода кода восстановления")
    def check_reset_password_page(self):
        return self.check_path("/reset-password") and self.check_displayed(
            ResetPasswordLocators.RESET_PASSWORD_BUTTON
        )

import allure

from locators.forgot_password_locators import ForgotPasswordLocators
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):
    """Page Object для восстановления пароля."""

    @allure.step("Проверить страницу восстановления пароля")
    def check_password_recovery_page(self):
        return self.check_path("/forgot-password") and self.check_displayed(ForgotPasswordLocators.RECOVERY_TITLE)

    def request_recovery(self, email):
        with allure.step("Запросить восстановление пароля"):
            self.send_keys(ForgotPasswordLocators.RECOVERY_EMAIL_INPUT, email)
            self.click(ForgotPasswordLocators.RECOVERY_BUTTON)
            return self.check_path("/reset-password")

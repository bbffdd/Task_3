import allure

from locators.auth_locators import AuthLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object для страницы входа."""

    @allure.step("Открыть страницу входа")
    def open(self):
        self.open_page("/login")

    @allure.step("Проверить страницу входа")
    def check_login_page(self):
        return self.current_path == "/login" and self.check_displayed(AuthLocators.LOGIN_TITLE)

    @allure.step("Перейти к восстановлению пароля")
    def click_password_recovery_link(self):
        self.click(AuthLocators.RECOVERY_LINK)

    def login(self, email, password):
        with allure.step("Войти в аккаунт"):
            self.send_keys(AuthLocators.EMAIL_INPUT, email)
            self.send_keys(AuthLocators.PASSWORD_INPUT, password)
            self.click(AuthLocators.LOGIN_BUTTON)
            return self.wait_for(lambda _: self.current_path != "/login")

    @allure.step("Прочитать тип поля пароля")
    def password_input_type(self):
        return self.attribute(AuthLocators.PASSWORD_INPUT, "type")

    @allure.step("Прочитать состояние поля пароля")
    def password_input_state(self):
        return {
            "type": self.password_input_type(),
            "active": AuthLocators.ACTIVE_INPUT_CLASS
            in (self.attribute(AuthLocators.PASSWORD_FIELD, "class") or ""),
        }

    @allure.step("Переключить видимость пароля")
    def toggle_password_visibility(self):
        expected_type = "text" if self.password_input_type() == "password" else "password"
        self.click(AuthLocators.PASSWORD_VISIBILITY_BUTTON)

        def field_matches():
            state = self.password_input_state()
            return state["type"] == expected_type and (
                expected_type != "text" or state["active"]
            )

        self.wait_for(lambda _: field_matches())
        return self.password_input_state()

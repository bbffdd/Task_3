import allure

from locators.account_locators import AccountLocators
from locators.order_history_locators import OrderHistoryLocators
from pages.base_page import BasePage


class AccountPage(BasePage):
    """Page Object для профиля пользователя."""

    @allure.step("Открыть личный кабинет")
    def open(self):
        self.open_page("/account")

    @allure.step("Проверить страницу профиля")
    def check_profile_page(self):
        return self.check_path("/account/profile") and self.check_displayed(AccountLocators.PROFILE_LINK)

    @allure.step("Перейти к истории заказов")
    def click_order_history_link(self):
        self.click(OrderHistoryLocators.ORDER_HISTORY_LINK)

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.click(AccountLocators.LOGOUT_BUTTON)
        return self.check_path("/login")

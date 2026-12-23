import re

import allure

from locators.order_history_locators import OrderHistoryLocators
from pages.base_page import BasePage


class OrderHistoryPage(BasePage):
    """Page Object для истории заказов пользователя."""

    @allure.step("Проверить страницу истории заказов")
    def check_order_history_page(self):
        return self.check_path("/account/order-history") and self.check_displayed(
            OrderHistoryLocators.ORDER_HISTORY_LINK
        )

    @allure.step("Перейти к истории заказов")
    def click_order_history_link(self):
        self.click(OrderHistoryLocators.ORDER_HISTORY_LINK)

    @allure.step("Проверить наличие заказа в истории")
    def check_order_in_history(self, number):
        def order_is_listed():
            for text in self.texts(OrderHistoryLocators.ORDER_HISTORY_ORDER_CARDS):
                match = re.search(r"#(\d+)", text)
                if match and int(match.group(1)) == number:
                    return True
            return False

        return self.wait_for(lambda _: order_is_listed()) is True

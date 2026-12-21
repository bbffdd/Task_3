import re

import allure

from locators.base_page_locators import BasePageLocators
from locators.feed_locators import FeedLocators
from pages.base_page import BasePage


class FeedPage(BasePage):
    """Page Object для ленты заказов."""

    @allure.step("Открыть ленту заказов")
    def open(self):
        self.open_page("/feed")

    @allure.step("Сохранить вкладку ленты")
    def remember_tab(self):
        self.saved_tab = self.current_tab()

    @allure.step("Вернуться на сохранённую вкладку ленты")
    def switch_to_saved_tab(self):
        self.switch_to_tab(self.saved_tab)

    @allure.step("Проверить страницу ленты заказов")
    def check_feed_page(self):
        return self.check_path("/feed") and self.check_displayed(FeedLocators.FEED_TITLE)

    @staticmethod
    def _number_from_text(text):
        match = re.search(r"#(\d+)", text)
        return int(match.group(1)) if match else None

    @allure.step("Прочитать номера заказов ленты")
    def order_numbers(self):
        numbers = [self._number_from_text(text) for text in self.texts(FeedLocators.ORDER_CARDS)]
        return [number for number in numbers if number is not None]

    @allure.step("Дождаться загрузки заказов ленты")
    def check_orders_loaded(self):
        return self.wait_for(lambda _: bool(self.elements(FeedLocators.ORDER_CARDS))) is True

    @allure.step("Открыть первый заказ ленты")
    def open_first_order(self):
        self.wait_for(lambda _: bool(self.elements(FeedLocators.ORDER_CARDS)))
        cards_text = self.texts(FeedLocators.ORDER_CARDS)
        if not cards_text:
            return None
        number = self._number_from_text(cards_text[0])
        self.click(FeedLocators.ORDER_CARDS)
        return number

    @allure.step("Проверить детали заказа")
    def check_order_details_visible(self, number):
        if number is None or not self.check_displayed(BasePageLocators.MODAL_CONTENT):
            return False
        content = self.text(BasePageLocators.MODAL_CONTENT)
        # В разметке первая буква «C» в слове «Состав» может быть латинской.
        return str(number) in content and re.search(r"[CС]остав", content) is not None

    @allure.step("Проверить наличие заказа в ленте")
    def check_order_in_feed(self, number):
        return self.wait_for(lambda _: number in self.order_numbers()) is True

    @allure.step("Прочитать счётчик выполненных заказов")
    def total_completed(self):
        counters = self.texts(FeedLocators.TOTAL_COMPLETED_COUNTER)
        return int(counters[0]) if counters and counters[0].isdigit() else None

    @allure.step("Прочитать счётчик заказов за сегодня")
    def total_today(self):
        counters = self.texts(FeedLocators.TOTAL_TODAY_COUNTER)
        return int(counters[0]) if counters and counters[0].isdigit() else None

    @allure.step("Дождаться точного значения счётчика выполненных заказов")
    def check_total_completed(self, expected):
        def counter_matches():
            return self.total_completed() == expected

        self.wait_for(lambda _: counter_matches())
        return self.total_completed()

    @allure.step("Дождаться точного значения счётчика заказов за сегодня")
    def check_total_today(self, expected):
        def counter_matches():
            return self.total_today() == expected

        self.wait_for(lambda _: counter_matches())
        return self.total_today()

    @allure.step("Прочитать номера заказов в работе")
    def in_progress_order_numbers(self):
        numbers = []
        for text in self.texts(FeedLocators.IN_PROGRESS_ORDER_ITEMS):
            match = re.fullmatch(r"\s*(\d+)\s*", text)
            if match:
                numbers.append(int(match.group(1)))
        return numbers

    @allure.step("Проверить заказ в разделе В работе")
    def check_order_in_progress(self, number):
        return self.wait_for(lambda _: number in self.in_progress_order_numbers()) is True

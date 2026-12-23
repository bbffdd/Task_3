import allure

from data import ORDER_CONFIRMATION_TEXT, INGREDIENT_DETAILS_TITLE
from locators.base_page_locators import BasePageLocators
from locators.constructor_locators import ConstructorLocators
from pages.base_page import BasePage


class ConstructorPage(BasePage):
    """Page Object для конструктора бургера."""

    @allure.step("Открыть конструктор")
    def open(self):
        self.open_page("/")

    @allure.step("Открыть конструктор в новой вкладке")
    def open_in_new_tab(self):
        self.open_new_tab("/")

    @allure.step("Проверить страницу конструктора")
    def check_constructor_page(self):
        return self.current_path == "/" and self.check_displayed(
            ConstructorLocators.CONSTRUCTOR_TITLE
        )

    @allure.step("Открыть детали первого ингредиента")
    def open_first_ingredient(self):
        name = self.text(ConstructorLocators.INGREDIENT_NAME)
        self.click(ConstructorLocators.INGREDIENT_CARDS)
        return name

    @allure.step("Проверить окно деталей ингредиента")
    def check_ingredient_details_visible(self):
        if not self.check_displayed(BasePageLocators.MODAL_CONTENT):
            return False
        return INGREDIENT_DETAILS_TITLE in self.text(BasePageLocators.MODAL_CONTENT)

    @allure.step("Проверить название ингредиента в окне")
    def check_ingredient_details_contain(self, name):
        return name in self.text(BasePageLocators.MODAL_CONTENT)

    @allure.step("Добавить первый ингредиент в заказ")
    def add_first_ingredient(self):
        def counter_value():
            counters = self.texts(ConstructorLocators.INGREDIENT_COUNTER)
            if not counters or not counters[0].isdigit():
                return None
            return int(counters[0])

        before = counter_value() or 0
        source = self.element(ConstructorLocators.INGREDIENT_CARDS)
        target = self.element(ConstructorLocators.CONSTRUCTOR_TOP_DROP_ZONE)
        self.drag_and_drop(source, target)

        def counter_increased():
            value = counter_value()
            return value is not None and value > before

        if not self.wait_for(lambda _: counter_increased()):
            return before, before
        return before, counter_value() or before

    @allure.step("Добавить начинку в заказ")
    def add_filling_ingredient(self):
        source = self.element(ConstructorLocators.FILLING_CARD)
        target = self.wait_for_presence(ConstructorLocators.FILLING_DROP_ZONE)
        self.drag_and_drop(source, target)
        return self.wait_for(
            lambda _: bool(self.elements(ConstructorLocators.FILLING_ITEM))
        ) is True

    @allure.step("Добавить булку и начинку в заказ")
    def add_order_ingredients(self):
        before, after = self.add_first_ingredient()
        return after > before and self.add_filling_ingredient()

    @allure.step("Оформить заказ")
    def place_order(self):
        self.click_react_button(ConstructorLocators.PLACE_ORDER_BUTTON)

        def confirmation_number():
            titles = self.texts(BasePageLocators.MODAL_TITLE)
            if not titles or not titles[0].strip().isdigit():
                return None
            content = self.texts(BasePageLocators.MODAL_CONTENT)
            if not content or ORDER_CONFIRMATION_TEXT not in content[0]:
                return None
            return int(titles[0].strip())

        # Сервер возвращает номер асинхронно, поэтому ждём подтверждение целиком.
        return self.wait_for(lambda _: confirmation_number()) or None

    @allure.step("Проверить подтверждение оформления заказа")
    def check_order_confirmation_visible(self, number):
        if number is None or not self.check_displayed(BasePageLocators.MODAL_CONTENT):
            return False
        content = self.text(BasePageLocators.MODAL_CONTENT)
        return str(number) in content and ORDER_CONFIRMATION_TEXT in content

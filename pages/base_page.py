from urllib.parse import urlparse

import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    TimeoutException,
)

from data import BASE_URL
from locators.base_page_locators import BasePageLocators


class BasePage:
    """Базовый Page Object: только здесь работают с WebDriver."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.verification_wait = WebDriverWait(driver, 5)

    @allure.step("Открыть страницу {path}")
    def open_page(self, path):
        self.driver.get(f"{BASE_URL}{path}")

    @property
    def current_path(self):
        return urlparse(self.driver.current_url).path

    @allure.step("Найти видимый элемент")
    def element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Найти видимые элементы")
    def elements(self, locator):
        try:
            return [
                element
                for element in self.driver.find_elements(*locator)
                if element.is_displayed()
            ]
        except StaleElementReferenceException:
            # Лента может перерисовываться при получении обновлений.
            return []

    @allure.step("Дождаться присутствия элемента")
    def wait_for_presence(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Прочитать текст элемента")
    def text(self, locator):
        return self.element(locator).text

    @allure.step("Прочитать тексты элементов")
    def texts(self, locator):
        for _ in range(3):
            try:
                return [element.text for element in self.elements(locator)]
            except StaleElementReferenceException:
                continue
        return []

    @allure.step("Прочитать атрибут элемента")
    def attribute(self, locator, name):
        return self.element(locator).get_attribute(name)

    def send_keys(self, locator, value):
        with allure.step("Ввести текст"):
            element = self.element(locator)
            element.clear()
            element.send_keys(value)

    @allure.step("Нажать на элемент")
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            # Firefox может блокировать обычный клик из-за скрытого слоя модального окна.
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Нажать на React-кнопку")
    def click_react_button(self, locator):
        if self.driver.capabilities.get("browserName") == "firefox":
            element = self.element(locator)
            # Firefox иногда не запускает обработчик кнопки при обычном клике.
            self.driver.execute_script("arguments[0].click();", element)
        else:
            self.click(locator)

    @allure.step("Проверить отображение элемента")
    def check_displayed(self, locator):
        try:
            self.verification_wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @allure.step("Проверить отсутствие элемента")
    def check_not_displayed(self, locator):
        try:
            self.verification_wait.until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @allure.step("Дождаться адреса {path}")
    def check_path(self, path):
        try:
            self.verification_wait.until(lambda driver: urlparse(driver.current_url).path == path)
            return True
        except TimeoutException:
            return False

    @allure.step("Дождаться условия")
    def wait_for(self, condition):
        try:
            return self.wait.until(condition)
        except TimeoutException:
            return False

    @allure.step("Открыть страницу в новой вкладке")
    def open_new_tab(self, path):
        self.driver.switch_to.new_window("tab")
        self.open_page(path)

    @allure.step("Получить идентификатор текущей вкладки")
    def current_tab(self):
        return self.driver.current_window_handle

    @allure.step("Переключиться на вкладку")
    def switch_to_tab(self, handle):
        self.driver.switch_to.window(handle)

    @allure.step("Перетащить элемент в конструктор")
    def drag_and_drop(self, source, target):
        if self.driver.capabilities.get("browserName") == "firefox":
            # Firefox требует синтетические события перетаскивания для конструктора.
            self.driver.execute_script(
                """
                const source = arguments[0], target = arguments[1];
                const dataTransfer = new DataTransfer();
                dataTransfer.setData('application/json', {});
                const events = [
                    [source, 'dragstart'], [target, 'dragenter'],
                    [target, 'dragover'], [target, 'drop'], [source, 'dragend']
                ];
                for (const [element, type] of events) {
                    element.dispatchEvent(new DragEvent(type, {
                        bubbles: true, cancelable: true, dataTransfer
                    }));
                }
                """,
                source,
                target,
            )
        else:
            ActionChains(self.driver).drag_and_drop(source, target).perform()

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.click(BasePageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Проверить закрытие модального окна")
    def check_modal_closed(self):
        return self.check_not_displayed(BasePageLocators.OPEN_MODAL)

    @allure.step("Перейти в конструктор")
    def click_constructor_link(self):
        self.click(BasePageLocators.CONSTRUCTOR_LINK)

    @allure.step("Перейти в ленту заказов")
    def click_feed_link(self):
        self.click(BasePageLocators.FEED_LINK)

    @allure.step("Перейти в личный кабинет")
    def click_account_link(self):
        self.click(BasePageLocators.ACCOUNT_LINK)

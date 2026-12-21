from selenium.webdriver.common.by import By


class OrderHistoryLocators:
    """Элементы страницы истории заказов."""

    ORDER_HISTORY_LINK = (By.XPATH, "//a[normalize-space()='История заказов']")
    ORDER_HISTORY_ORDER_CARDS = (By.CSS_SELECTOR, 'li[class*="OrderHistory_listItem"]')

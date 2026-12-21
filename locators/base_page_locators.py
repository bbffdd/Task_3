from selenium.webdriver.common.by import By


class BasePageLocators:
    """Общие элементы шапки и модальных окон."""

    CONSTRUCTOR_LINK = (By.XPATH, "//a[.//p[normalize-space()='Конструктор']]")
    FEED_LINK = (By.XPATH, "//a[.//p[normalize-space()='Лента Заказов']]")
    ACCOUNT_LINK = (By.XPATH, "//a[.//p[normalize-space()='Личный Кабинет']]")

    OPEN_MODAL = (By.CSS_SELECTOR, 'section[class*="Modal_modal_opened"]')
    MODAL_CONTENT = (
        By.CSS_SELECTOR,
        'section[class*="Modal_modal_opened"] div[class*="Modal_modal__contentBox"]',
    )
    MODAL_TITLE = (
        By.CSS_SELECTOR,
        'section[class*="Modal_modal_opened"] h2',
    )
    MODAL_CLOSE_BUTTON = (
        By.CSS_SELECTOR,
        'section[class*="Modal_modal_opened"] button[class*="Modal_modal__close"]',
    )

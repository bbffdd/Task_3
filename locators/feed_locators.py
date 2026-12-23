from selenium.webdriver.common.by import By


class FeedLocators:
    """Элементы ленты заказов и её счётчиков."""

    FEED_TITLE = (By.XPATH, "//h1[normalize-space()='Лента заказов']")
    ORDER_CARDS = (By.CSS_SELECTOR, 'a[href^="/feed/"]')
    TOTAL_COMPLETED_COUNTER = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за все время:']"
        "/following-sibling::p[contains(@class,'OrderFeed_number')][1]",
    )
    TOTAL_TODAY_COUNTER = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за сегодня:']"
        "/following-sibling::p[contains(@class,'OrderFeed_number')][1]",
    )
    IN_PROGRESS_ORDER_ITEMS = (
        By.CSS_SELECTOR,
        'ul[class*="OrderFeed_orderList"]:not([class*="OrderFeed_orderListReady"]) li',
    )

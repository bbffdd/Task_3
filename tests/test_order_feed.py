import allure


@allure.epic("UI-тестирование Stellar Burgers")
@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("Клик по заказу открывает его детали")
    def test_order_details(self, feed_page):
        feed_page.open()
        number = feed_page.open_first_order()
        assert number is not None
        assert feed_page.check_order_details_visible(number)

    @allure.title("Заказ пользователя из истории отображается в ленте")
    def test_user_order_is_visible_in_feed(
        self, user_session, account_page, order_history_page, feed_page, api_order
    ):
        assert api_order["is_new"]
        account_page.open()
        order_history_page.click_order_history_link()
        assert order_history_page.check_order_history_page()
        assert order_history_page.check_order_in_history(api_order["number"])
        feed_page.open()
        assert feed_page.check_order_in_feed(api_order["number"])

    @allure.title("Новый заказ увеличивает счётчик Выполнено за всё время")
    def test_total_completed_increases(self, feed_page, api_order):
        feed_page.open()
        assert feed_page.check_orders_loaded()
        assert feed_page.check_total_completed(api_order["after_total"])
        assert api_order["after_total"] == api_order["before_total"] + 1

    @allure.title("Новый заказ увеличивает счётчик Выполнено за сегодня")
    def test_total_today_increases(self, feed_page, api_order):
        feed_page.open()
        assert feed_page.check_orders_loaded()
        assert feed_page.check_total_today(api_order["after_today"])
        assert api_order["after_today"] == api_order["before_today"] + 1

    @allure.title("Новый заказ появляется в разделе В работе")
    def test_new_order_is_in_progress(self, feed_page, ui_order_in_progress):
        assert feed_page.check_order_in_progress(ui_order_in_progress)

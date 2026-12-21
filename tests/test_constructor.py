import allure


@allure.epic("UI-тестирование Stellar Burgers")
@allure.feature("Конструктор")
class TestConstructor:
    @allure.title("Клик по «Конструктор» открывает конструктор")
    def test_open_constructor(self, feed_page, constructor_page):
        feed_page.open()
        feed_page.click_constructor_link()
        assert constructor_page.check_constructor_page()

    @allure.title("Клик по «Лента заказов» открывает ленту")
    def test_open_feed(self, constructor_page, feed_page):
        constructor_page.open()
        constructor_page.click_feed_link()
        assert feed_page.check_feed_page()

    @allure.title("Клик по ингредиенту открывает его детали")
    def test_ingredient_details(self, constructor_page):
        constructor_page.open()
        name = constructor_page.open_first_ingredient()
        assert constructor_page.check_ingredient_details_visible()
        assert constructor_page.check_ingredient_details_contain(name)

    @allure.title("Крестик закрывает окно деталей ингредиента")
    def test_close_ingredient_details(self, constructor_page):
        constructor_page.open()
        constructor_page.open_first_ingredient()
        assert constructor_page.check_ingredient_details_visible()
        constructor_page.close_modal()
        assert constructor_page.check_modal_closed()

    @allure.title("Добавление ингредиента увеличивает его каунтер")
    def test_add_ingredient_increases_counter(self, constructor_page):
        constructor_page.open()
        before, after = constructor_page.add_first_ingredient()
        assert after > before

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authenticated_user_can_place_order(
        self, constructor_page, user_session
    ):
        constructor_page.open()
        assert constructor_page.add_order_ingredients()
        number = constructor_page.place_order()
        assert number is not None
        assert constructor_page.check_order_confirmation_visible(number)

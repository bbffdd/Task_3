import allure


@allure.epic("UI-тестирование Stellar Burgers")
@allure.feature("Личный кабинет")
class TestAccount:
    @allure.title("Клик по «Личный кабинет» открывает профиль")
    def test_open_personal_account(
        self, constructor_page, account_page, user_session
    ):
        constructor_page.open()
        constructor_page.click_account_link()
        assert account_page.check_profile_page()

    @allure.title("Клик по «История заказов» открывает раздел истории")
    def test_open_order_history(
        self, account_page, order_history_page, user_session
    ):
        account_page.open()
        order_history_page.click_order_history_link()
        assert order_history_page.check_order_history_page()

    @allure.title("Выход завершает сессию и открывает страницу входа")
    def test_logout(self, account_page, login_page, user_session):
        account_page.open()
        assert account_page.logout()
        assert login_page.check_login_page()

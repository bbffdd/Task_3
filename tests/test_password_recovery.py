import allure


@allure.epic("UI-тестирование Stellar Burgers")
@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Кнопка «Восстановить пароль» открывает страницу восстановления")
    def test_open_password_recovery(self, login_page, forgot_password_page):
        login_page.open()
        login_page.click_password_recovery_link()
        assert forgot_password_page.check_password_recovery_page()

    @allure.title("Запрос восстановления пароля открывает страницу ввода кода")
    def test_request_password_recovery(
        self, login_page, forgot_password_page, reset_password_page, api_user
    ):
        login_page.open()
        login_page.click_password_recovery_link()
        assert forgot_password_page.request_recovery(api_user["email"])
        assert reset_password_page.check_reset_password_page()

import allure


@allure.epic("UI-тестирование Stellar Burgers")
@allure.feature("Авторизация")
class TestLogin:
    @allure.title("Клик по кнопке показа пароля активирует и подсвечивает поле пароля")
    def test_password_visibility_activates_field(self, login_page):
        login_page.open()
        initial_state = login_page.password_input_state()
        assert initial_state["type"] == "password"

        shown_state = login_page.toggle_password_visibility()
        assert shown_state["type"] == "text"
        assert shown_state["active"] is True

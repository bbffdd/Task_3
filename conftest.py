import time

import allure
import pytest

from api import (
    create_order,
    delete_user,
    get_feed,
    get_ingredients,
    get_order,
    register_user,
)
from browser_factory import DriverFactory
from helpers import generate_user_data
from pages.account_page import AccountPage
from pages.constructor_page import ConstructorPage
from pages.feed_page import FeedPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.order_history_page import OrderHistoryPage
from pages.reset_password_page import ResetPasswordPage


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        choices=["chrome", "firefox", "all"],
        default="all",
        help="Браузер для запуска: chrome, firefox или all",
    )


def pytest_generate_tests(metafunc):
    if "browser_name" in metafunc.fixturenames:
        selected = metafunc.config.getoption("--browser")
        browsers = ["chrome", "firefox"] if selected == "all" else [selected]
        metafunc.parametrize("browser_name", browsers)


@pytest.fixture
def browser_name(request):
    return request.param


@pytest.fixture
def driver(browser_name):
    allure.dynamic.label("browser", browser_name)
    browser = DriverFactory.create(browser_name)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture
def forgot_password_page(driver):
    return ForgotPasswordPage(driver)


@pytest.fixture
def reset_password_page(driver):
    return ResetPasswordPage(driver)


@pytest.fixture
def constructor_page(driver):
    return ConstructorPage(driver)


@pytest.fixture
def account_page(driver):
    return AccountPage(driver)


@pytest.fixture
def order_history_page(driver):
    return OrderHistoryPage(driver)


@pytest.fixture
def feed_page(driver):
    return FeedPage(driver)


@pytest.fixture
def api_user():
    credentials = generate_user_data()
    response = register_user(credentials)
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True

    user = {
        **credentials,
        "accessToken": body["accessToken"],
        "refreshToken": body["refreshToken"],
    }
    try:
        yield user
    finally:
        # pytest выполнит очистку даже при падении теста.
        cleanup_response = delete_user(user["accessToken"])
        assert cleanup_response.status_code == 202
        assert cleanup_response.json()["success"] is True


@pytest.fixture
def user_session(login_page, api_user):
    login_page.open()
    assert login_page.login(api_user["email"], api_user["password"])
    return api_user


@pytest.fixture
def ingredient_ids():
    response = get_ingredients()
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    ids = [ingredient["_id"] for ingredient in body["data"]]
    assert ids
    return ids


def _read_feed():
    response = get_feed(timeout=5)
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    return body


def _wait_for_order_on_feed(number, timeout=30):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        response = get_order(number, timeout=5)
        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        order = next(
            (item for item in body.get("orders", []) if item["number"] == number),
            None,
        )

        if order is not None and order.get("status") == "done":
            feed = _read_feed()
            numbers = {item["number"] for item in feed.get("orders", [])}
            if number in numbers:
                return feed
        time.sleep(1)

    pytest.fail(f"Заказ {number} не завершился или не появился в ленте")


@pytest.fixture
def api_order(api_user, ingredient_ids):
    before = _read_feed()
    before_numbers = {item["number"] for item in before.get("orders", [])}

    response = create_order(
        {"ingredients": [ingredient_ids[0]]}, api_user["accessToken"]
    )
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    number = body["order"]["number"]
    assert isinstance(number, int)

    after = _wait_for_order_on_feed(number)
    after_numbers = {item["number"] for item in after.get("orders", [])}
    assert after_numbers - before_numbers == {number}
    assert after["total"] == before["total"] + 1
    assert after["totalToday"] == before["totalToday"] + 1

    return {
        "number": number,
        "after_total": after["total"],
        "after_today": after["totalToday"],
    }


@pytest.fixture
def ui_order_in_progress(user_session, feed_page, constructor_page):
    # Открытая лента нужна, чтобы увидеть заказ в «В работе» до перезагрузки.
    feed_page.open()
    assert feed_page.check_orders_loaded()
    feed_page.remember_tab()
    constructor_page.open_in_new_tab()
    assert constructor_page.add_order_ingredients()
    number = constructor_page.place_order()
    assert number is not None
    feed_page.switch_to_saved_tab()
    return number

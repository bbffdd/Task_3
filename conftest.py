import time
import traceback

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


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    # Сохраняем отчёт, чтобы в финале теста можно было отличить его падение.
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture
def api_user(request):
    credentials = generate_user_data()
    response = register_user(credentials)
    token = None
    try:
        assert response.status_code == 200
        body = response.json()
        token = body.get("accessToken")
        assert body["success"] is True
        user = {**credentials, "accessToken": token, "refreshToken": body["refreshToken"]}
        yield user
    finally:
        if token:
            try:
                # Удаляем пользователя даже при падении теста.
                cleanup_response = delete_user(token)
                assert cleanup_response.status_code == 202
                assert cleanup_response.json()["success"] is True
            except Exception:
                call_report = getattr(request.node, "rep_call", None)
                setup_report = getattr(request.node, "rep_setup", None)
                test_failed = call_report is None or call_report.failed
                if setup_report is not None:
                    test_failed = test_failed or setup_report.failed
                if not test_failed:
                    raise
                # Исходное исключение теста сохраняется, ошибка очистки видна в отчёте.
                request.node.add_report_section(
                    "teardown", "api_user cleanup", traceback.format_exc()
                )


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


@pytest.fixture
def api_order(user_session, ingredient_ids, feed_page):
    # Открываем ленту до создания заказа, чтобы она получала обновления в реальном времени.
    feed_page.open()
    assert feed_page.check_orders_loaded()

    before_response = get_feed(timeout=5)
    assert before_response.status_code == 200
    before_body = before_response.json()
    assert before_body["success"] is True
    before_numbers = {order["number"] for order in before_body.get("orders", [])}

    # Булка добавляется дважды, как при перетаскивании в конструктор.
    response = create_order(
        {"ingredients": [ingredient_ids[0], ingredient_ids[0]]},
        user_session["accessToken"],
    )
    assert response.status_code == 200
    body = response.json()
    assert body["success"] is True
    number = body["order"]["number"]
    assert isinstance(number, int)

    # Ждём завершения именно этого заказа и точного обновления ленты.
    deadline = time.monotonic() + 30
    while True:
        order_response = get_order(number, timeout=5)
        assert order_response.status_code == 200
        order_body = order_response.json()
        assert order_body["success"] is True
        order = next(
            (
                item
                for item in order_body.get("orders", [])
                if item["number"] == number
            ),
            None,
        )
        order_done = order is not None and order["status"] == "done"

        after_response = get_feed(timeout=5)
        assert after_response.status_code == 200
        after_body = after_response.json()
        assert after_body["success"] is True
        after_numbers = {order["number"] for order in after_body.get("orders", [])}
        new_numbers = after_numbers - before_numbers
        counters_exact = (
            after_body["total"] == before_body["total"] + 1
            and after_body["totalToday"] == before_body["totalToday"] + 1
        )
        if (
            order_done
            and number in after_numbers
            and new_numbers == {number}
            and counters_exact
        ):
            break
        if time.monotonic() >= deadline:
            pytest.fail(
                f"Заказ {number} не завершился или лента не обновилась точно за 30 секунд"
            )
        time.sleep(1)

    return {
        "number": number,
        "before_total": before_body["total"],
        "after_total": after_body["total"],
        "before_today": before_body["totalToday"],
        "after_today": after_body["totalToday"],
    }


def _wait_for_order_on_feed(number, timeout=30):
    deadline = time.monotonic() + timeout
    while True:
        order_response = get_order(number, timeout=5)
        assert order_response.status_code == 200
        order_body = order_response.json()
        assert order_body["success"] is True
        order = next(
            (
                item
                for item in order_body.get("orders", [])
                if item["number"] == number
            ),
            None,
        )

        if order is not None and order.get("status") == "done":
            feed_response = get_feed(timeout=5)
            assert feed_response.status_code == 200
            feed_body = feed_response.json()
            assert feed_body["success"] is True
            feed_numbers = {item["number"] for item in feed_body.get("orders", [])}
            if number in feed_numbers:
                return

        if time.monotonic() >= deadline:
            pytest.fail(
                f"Заказ {number} не завершился или не появился в ленте за {timeout} секунд"
            )
        time.sleep(1)


@pytest.fixture
def ui_order_in_progress(user_session, feed_page, constructor_page):
    # Лента остаётся открытой в отдельной вкладке во время оформления заказа.
    feed_page.open()
    assert feed_page.check_orders_loaded()
    feed_page.remember_tab()
    constructor_page.open_in_new_tab()
    assert constructor_page.add_order_ingredients()
    number = constructor_page.place_order()
    assert number is not None

    # Проверка интерфейса выполняется только после подтверждения операции на сервере.
    _wait_for_order_on_feed(number)
    feed_page.switch_to_saved_tab()
    # Перезагружаем ленту, чтобы не зависеть от обновлений в фоновой вкладке.
    feed_page.open()
    assert feed_page.check_orders_loaded()
    return number

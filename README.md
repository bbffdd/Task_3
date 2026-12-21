# Stellar Burgers — автотесты интерфейса

Проект проверяет основные сценарии Stellar Burgers на реальном стенде. Автотесты запускаются в Google Chrome и Mozilla Firefox и формируют отчёт Allure.

## Структура проекта

- `tests/` — тесты по темам: авторизация, восстановление пароля, личный кабинет, конструктор и лента заказов.
- `pages/` — Page Object для каждой страницы и общий `BasePage` с работой браузера.
- `locators/` — локаторы элементов, сгруппированные по страницам.
- `api.py` — запросы к API стенда.
- `conftest.py` — браузер, пользователи, заказы и другие фикстуры.
- `browser_factory.py` — создание браузера и настройка драйвера.
- `data.py`, `helpers.py` — адреса стенда и данные для тестов.

## Требования и их реализация

### Восстановление пароля

- Переход по кнопке «Восстановить пароль» проверяет `TestPasswordRecovery.test_open_password_recovery`. Клик выполняет `LoginPage.click_password_recovery_link`, страницу проверяет `ForgotPasswordPage.check_password_recovery_page`.
- Ввод почты и нажатие «Восстановить» проверяет `TestPasswordRecovery.test_request_password_recovery`. Действия находятся в `ForgotPasswordPage.request_recovery`, переход к вводу кода — в `ResetPasswordPage.check_reset_password_page`.
- Клик по кнопке показа пароля активирует и подсвечивает поле. Это проверяет `TestLogin.test_password_visibility_activates_field` через `LoginPage.toggle_password_visibility` и `LoginPage.password_input_state`.

### Личный кабинет

- Переход в профиль проверяет `TestAccount.test_open_personal_account`: `BasePage.click_account_link` и `AccountPage.check_profile_page`.
- Переход в «Историю заказов» проверяет `TestAccount.test_open_order_history`: `AccountPage.click_order_history_link` и `OrderHistoryPage.check_order_history_page`.
- Выход из аккаунта проверяет `TestAccount.test_logout`: `AccountPage.logout` и `LoginPage.check_login_page`.

### Конструктор и лента заказов

- Переход в конструктор проверяет `TestConstructor.test_open_constructor`: `BasePage.click_constructor_link` и `ConstructorPage.check_constructor_page`.
- Переход в ленту проверяет `TestConstructor.test_open_feed`: `BasePage.click_feed_link` и `FeedPage.check_feed_page`.
- Окно деталей ингредиента проверяют `TestConstructor.test_ingredient_details` и `TestConstructor.test_close_ingredient_details`: методы `ConstructorPage` для открытия и проверки окна, а также `BasePage.close_modal` и `BasePage.check_modal_closed`.
- Увеличение счётчика ингредиента проверяет `TestConstructor.test_add_ingredient_increases_counter`: `ConstructorPage.add_first_ingredient` сравнивает счётчик до и после перетаскивания.
- Оформление заказа авторизованным пользователем проверяет `TestConstructor.test_authenticated_user_can_place_order`: фикстура `user_session`, `ConstructorPage.place_order` и `ConstructorPage.check_order_confirmation_visible`.

### Лента заказов

- Открытие деталей заказа проверяет `TestOrderFeed.test_order_details`: `FeedPage.open_first_order` и `FeedPage.check_order_details_visible`.
- Заказ из истории пользователя отображается в ленте: `TestOrderFeed.test_user_order_is_visible_in_feed` использует `api_order`, `OrderHistoryPage.check_order_in_history` и `FeedPage.check_order_in_feed`.
- Увеличение «Выполнено за всё время» проверяет `TestOrderFeed.test_total_completed_increases`: фикстура `api_order` фиксирует точное изменение счётчика, а `FeedPage.check_total_completed` сверяет значение в интерфейсе.
- Увеличение «Выполнено за сегодня» проверяет `TestOrderFeed.test_total_today_increases`: `api_order` и `FeedPage.check_total_today`.
- Номер нового заказа появляется в разделе «В работе»: `TestOrderFeed.test_new_order_is_in_progress` использует `ui_order_in_progress` и `FeedPage.check_order_in_progress`.

## Запуск тестов

Создай виртуальное окружение и установи зависимости:

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

Запуск в одном браузере:

```bash
pytest --browser=chrome
pytest --browser=firefox
```

Запуск в обоих браузерах:

```bash
pytest --browser=all
```

По умолчанию браузер открывается в обычном режиме. Для фонового запуска добавь `HEADLESS=1`. Если драйвер уже установлен локально, его путь можно передать через `CHROMEDRIVER_PATH` или `GECKODRIVER_PATH`.

## Тестовые данные

Тестовые пользователи создаются через API в фикстуре `api_user` и удаляются в финале теста, даже если тест упал. Браузер также закрывается в блоке завершения.

Заказы остаются на стенде: API стенда не предоставляет метод их удаления. Это осознанное ограничение текущего стенда, а не пропущенная очистка в коде.

## Allure

Сформировать отчёт можно так:

```bash
pytest --browser=all --alluredir=allure-results
allure generate allure-results -o allure-report --clean
```

Готовый статический отчёт находится в `allure-report/`. Названия тестов, шаги и описания в отчёте на русском языке.

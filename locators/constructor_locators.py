from selenium.webdriver.common.by import By


class ConstructorLocators:
    """Элементы конструктора бургера."""

    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[normalize-space()='Соберите бургер']")
    INGREDIENT_CARDS = (By.CSS_SELECTOR, 'a[href^="/ingredient/"]')
    INGREDIENT_NAME = (
        By.CSS_SELECTOR,
        '[class*="BurgerIngredient_ingredient__text"]',
    )
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, '[class*="counter_counter__num"]')
    CONSTRUCTOR_TOP_DROP_ZONE = (By.CSS_SELECTOR, ".constructor-element_pos_top")
    FILLING_CARD = (
        By.XPATH,
        "//a[contains(@href, '/ingredient/') and contains(., 'Соус')]",
    )
    FILLING_DROP_ZONE = (
        By.CSS_SELECTOR,
        '[class*="BurgerConstructor_basket__listContainer"]',
    )
    FILLING_ITEM = (
        By.XPATH,
        "//*[contains(@class, 'BasketItem_basketItem__listItem') and contains(., 'Соус')]",
    )
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ']")

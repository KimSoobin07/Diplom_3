import allure
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Нажать на кнопку «Конструктор»")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать на кнопку «Лента заказов»")
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Кликнуть на первый ингредиент")
    def click_first_ingredient(self):
        self.click(MainPageLocators.BUN_INGREDIENT)

    @allure.step("Проверить, что модальное окно деталей открыто")
    def is_modal_opened(self):
        return self.wait_visible(MainPageLocators.MODAL_WINDOW).is_displayed()

    @allure.step("Закрыть модальное окно крестиком")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_invisible(MainPageLocators.MODAL_WINDOW)

    @allure.step("Получить значение счётчика первого ингредиента")
    def get_ingredient_counter(self):
        return int(self.get_text(MainPageLocators.INGREDIENT_COUNTER))

    @allure.step("Добавить первый ингредиент в корзину конструктора")
    def add_ingredient_to_basket(self):
        self.drag_and_drop(MainPageLocators.BUN_INGREDIENT, MainPageLocators.BASKET_CONSTRUCTOR)

    @allure.step("Оформить заказ и получить его реальный номер")
    def create_order_and_get_number(self):
        self.add_ingredient_to_basket()
        self.click(MainPageLocators.MAKE_ORDER_BUTTON)
        # Ждём, пока заглушка 9999 сменится на реальный номер заказа
        WebDriverWait(self.driver, 15).until(
            lambda d: d.find_element(*MainPageLocators.ORDER_NUMBER_IN_MODAL).text.isdigit()
            and d.find_element(*MainPageLocators.ORDER_NUMBER_IN_MODAL).text != "9999"
        )
        order_number = self.get_text(MainPageLocators.ORDER_NUMBER_IN_MODAL)
        self.close_modal()
        return order_number

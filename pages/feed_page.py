import allure
from selenium.webdriver.support.wait import WebDriverWait
from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage


class FeedPage(BasePage):
    @allure.step("Получить счётчик «Выполнено за все время»")
    def get_total_orders(self):
        return int(self.get_text(FeedPageLocators.TOTAL_ORDERS_COUNT))

    @allure.step("Получить счётчик «Выполнено за сегодня»")
    def get_today_orders(self):
        return int(self.get_text(FeedPageLocators.TODAY_ORDERS_COUNT))

    @allure.step("Проверить, что номер заказа {order_number} появился в разделе «В работе»")
    def is_order_in_progress(self, order_number):
        formatted_number = f"0{order_number}"
        WebDriverWait(self.driver, 15).until(
            lambda d: any(
                formatted_number in el.text or order_number in el.text
                for el in d.find_elements(*FeedPageLocators.ORDERS_IN_PROGRESS_LIST)
            )
        )
        return True

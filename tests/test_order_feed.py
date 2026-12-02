import allure
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from urls import Urls


@allure.feature("Раздел «Лента заказов»")
class TestOrderFeed:

    @allure.title("Увеличение счётчика «Выполнено за всё время» при создании нового заказа")
    def test_total_orders_counter_increases(self, driver, registered_user):
        login_page = LoginPage(driver)
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        main_page.open(Urls.FEED_URL)
        total_before = feed_page.get_total_orders()

        login_page.open(Urls.LOGIN_URL)
        login_page.login(registered_user["email"], registered_user["password"])
        main_page.create_order_and_get_number()

        main_page.click_order_feed()
        total_after = feed_page.get_total_orders()

        assert total_after > total_before

    @allure.title("Увеличение счётчика «Выполнено за сегодня» при создании нового заказа")
    def test_today_orders_counter_increases(self, driver, registered_user):
        login_page = LoginPage(driver)
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        main_page.open(Urls.FEED_URL)
        today_before = feed_page.get_today_orders()

        login_page.open(Urls.LOGIN_URL)
        login_page.login(registered_user["email"], registered_user["password"])
        main_page.create_order_and_get_number()

        main_page.click_order_feed()
        today_after = feed_page.get_today_orders()

        assert today_after > today_before

    @allure.title("Появление номера оформленного заказа в разделе «В работе»")
    def test_created_order_appears_in_progress(self, driver, registered_user):
        login_page = LoginPage(driver)
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        login_page.open(Urls.LOGIN_URL)
        login_page.login(registered_user["email"], registered_user["password"])
        order_number = main_page.create_order_and_get_number()

        main_page.click_order_feed()

        assert feed_page.is_order_in_progress(order_number) is True

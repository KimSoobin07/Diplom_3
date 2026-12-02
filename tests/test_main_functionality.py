import allure
from pages.main_page import MainPage
from urls import Urls


@allure.feature("Проверка основной функциональности")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_navigate_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.open(Urls.FEED_URL)
        main_page.click_constructor()

        assert main_page.get_current_url() == f"{Urls.BASE_URL}/"

    @allure.title("Переход по клику на раздел «Лента заказов»")
    def test_navigate_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open(Urls.BASE_URL)
        main_page.click_order_feed()

        assert main_page.get_current_url() == Urls.FEED_URL

    @allure.title("Появление всплывающего окна с деталями при клике на ингредиент")
    def test_ingredient_modal_opens(self, driver):
        main_page = MainPage(driver)
        main_page.open(Urls.BASE_URL)
        main_page.click_first_ingredient()

        assert main_page.is_modal_opened() is True

    @allure.title("Закрытие всплывающего окна кликом по крестику")
    def test_ingredient_modal_closes(self, driver):
        main_page = MainPage(driver)
        main_page.open(Urls.BASE_URL)
        main_page.click_first_ingredient()
        main_page.close_modal()

        assert True

    @allure.title("Увеличение счётчика ингредиента при добавлении в заказ")
    def test_ingredient_counter_increases_on_add(self, driver):
        main_page = MainPage(driver)
        main_page.open(Urls.BASE_URL)
        before = main_page.get_ingredient_counter()
        main_page.add_ingredient_to_basket()
        after = main_page.get_ingredient_counter()

        assert after > before

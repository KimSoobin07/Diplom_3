import allure
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step("Авторизоваться пользователем")
    def login(self, email, password):
        self.fill_input(LoginPageLocators.EMAIL_INPUT, email)
        self.fill_input(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)

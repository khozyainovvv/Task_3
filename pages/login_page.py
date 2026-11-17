import allure
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step("Заполнение поля «Email»")
    def fill_email(self, email):
        self.find_element(LoginPageLocators.EMAIL_INPUT).send_keys(email)

    @allure.step("Заполнение поля «Пароль»")
    def fill_password(self, password):
        self.find_element(LoginPageLocators.PASSWORD_INPUT).send_keys(password)

    @allure.step("Клик по кнопке «Войти»")
    def click_login(self):
        self.click(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Авторизация пользователя")
    def login(self, email, password):
        self.fill_email(email)
        self.fill_password(password)
        self.click_login()

    @allure.step("Клик по ссылке «Восстановить пароль»")
    def click_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    @allure.step("Клик по ссылке «Зарегистрироваться»")
    def click_register(self):
        self.click(LoginPageLocators.REGISTER_LINK)
        
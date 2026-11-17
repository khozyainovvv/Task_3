import allure
from locators.register_page_locators import RegisterPageLocators
from pages.base_page import BasePage


class RegisterPage(BasePage):

    @allure.step("Заполнение поля «Имя»")
    def fill_name(self, name):
        self.find_element(RegisterPageLocators.NAME_INPUT).send_keys(name)

    @allure.step("Заполнение поля «Email»")
    def fill_email(self, email):
        self.find_element(RegisterPageLocators.EMAIL_INPUT).send_keys(email)

    @allure.step("Заполнение поля «Пароль»")
    def fill_password(self, password):
        self.find_element(RegisterPageLocators.PASSWORD_INPUT).send_keys(password)

    @allure.step("Клик по кнопке «Зарегистрироваться»")
    def click_register(self):
        self.click(RegisterPageLocators.REGISTER_BUTTON)

    @allure.step("Клик по ссылке «Войти»")
    def click_login_link(self):
        self.click(RegisterPageLocators.LOGIN_LINK)
        
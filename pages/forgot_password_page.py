import allure
from locators.forgot_password_page_locators import ForgotPasswordPageLocators
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):

    @allure.step("Заполнение поля «Email»")
    def fill_email(self, email):
        self.find_element(ForgotPasswordPageLocators.EMAIL_INPUT).send_keys(email)

    @allure.step("Клик по кнопке «Восстановить»")
    def click_restore(self):
        self.click(ForgotPasswordPageLocators.RESTORE_BUTTON)

    @allure.step("Клик по кнопке показать/скрыть пароль")
    def click_show_password(self):
        self.click(ForgotPasswordPageLocators.SHOW_PASSWORD_BUTTON)

    @allure.step("Проверка активности поля пароля")
    def is_password_input_active(self) -> bool:
        element = self.find_element(ForgotPasswordPageLocators.PASSWORD_INPUT)
        return element.get_attribute("type") == "text"
    
from pages.base_page import BasePage
from locators.main_locators import MainPageLocators
import allure


# Класс Вопрос о важном
class MainPage(BasePage):

    @allure.step('Клик на вопрос')
    def click_to_question(self, num):
        locator_q_formatted = self.format_locators(MainPageLocators.QUESTIONS_BUTTON, num)
        self.scroll_to_element(MainPageLocators.EIGHTH_QUESTION_BUTTON)
        self.click_to_element(locator_q_formatted)

    @allure.step('Получение ответа на вопрос')
    def get_answer_text(self, num):
        locator_a_formatted = self.format_locators(MainPageLocators.ANSWER_TEXT, num)
        return self.get_text_from_element(locator_a_formatted)

    @allure.step('Проверка полученного ответа')
    def check_answer(self, num):
        self.click_to_question(num)
        return self.get_answer_text(num)

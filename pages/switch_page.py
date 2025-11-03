from pages.base_page import BasePage
from locators.order_locators import OrderPageLocators
from locators.main_locators import MainPageLocators
from locators.switch_locators import SwitchPageLocators
import allure


# Класс Вопрос о важном
class SwitchPage(BasePage):

    @allure.step('Клик на лого Самокат со страницы заказа')
    def click_to_scooter(self):
        self.click_to_element(OrderPageLocators.SCOOTER_BUTTON)
        main_element = self.find_element_with_wait(MainPageLocators.SLOGAN_TEXT)
        return main_element

    @allure.step('Клик на лого Яндекс')
    def click_to_yandex(self):
        self.click_to_element(OrderPageLocators.YANDEX_BUTTON)
        self.switch_to_window()
        yandex_element = self.find_element_with_wait(SwitchPageLocators.ARTICLE_BUTTON)
        return yandex_element

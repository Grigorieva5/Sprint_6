from pages.base_page import BasePage
from locators.order_locators import OrderPageLocators
import allure
from helpers import *


class OrderPage(BasePage):

    @allure.step('Заполнение первой страницы заказа')
    def set_first_page_info(self, data):
        self.add_text_to_element(OrderPageLocators.NAME_FIELD, data["name"])
        self.add_text_to_element(OrderPageLocators.SURNAME_FIELD, data["surname"])
        self.add_text_to_element(OrderPageLocators.ADDRESS_FIELD, data["address"])
        self.click_to_element(OrderPageLocators.STATION_DROPTOWN)
        self.click_to_element(OrderPageLocators.METRO_STATION)
        self.add_text_to_element(OrderPageLocators.PHONE_FIELD, data["phone"])
        self.click_to_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполнение второй страницы заказа')
    def set_second_page_info(self, data):
         self.find_element_with_wait(OrderPageLocators.PERIOD_FIELD)
         self.click_to_element(OrderPageLocators.PERIOD_FIELD)
         self.click_to_element(OrderPageLocators.RENTAL_PERIOD)
         self.click_to_element(OrderPageLocators.COLOR_BLACK)
         self.add_text_to_element(OrderPageLocators.COMMENT_FIELD, data["comment"])
         self.find_element_with_wait(OrderPageLocators.DATE_FIELD)
         self.add_text_to_element(OrderPageLocators.DATE_FIELD, TestHelpers.generate_date())
         self.click_to_element(OrderPageLocators.ORDER_BUTTON)

    @allure.step('Подтверждение заказа')
    def confirm_order(self):
        self.find_element_with_wait(OrderPageLocators.CONFIRM_MODAL)
        self.click_to_element(OrderPageLocators.YES_BUTTON)
        self.find_element_with_wait(OrderPageLocators.SUCCESS_MODAL)
        return self.get_text_from_element(OrderPageLocators.VIEW_STATUS_BUTTON)     
   
    @allure.step('Полное заполнение информации о заказе')
    def set_info(self, order_data):
        self.set_first_page_info(order_data)
        self.set_second_page_info(order_data)
        return self.confirm_order()
    
    @allure.step('Проверка оформленного заказа')
    def check_order(self):
        return self.get_text_from_element(OrderPageLocators.VIEW_STATUS_BUTTON)


                                





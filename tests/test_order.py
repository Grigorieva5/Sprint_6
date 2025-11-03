import pytest
from data import *
from pages.order_page import OrderPage
from url import *
import allure
from locators.main_locators import MainPageLocators



class TestOrderPage:

    @allure.title('Тест на проверку оформления заказа')
    @pytest.mark.parametrize('locator, order_data',
        [
            (MainPageLocators.ORDER_BUTTON_UP, order_1_data),
            (MainPageLocators.ORDER_BUTTON_DOWN, order_2_data) 
        ] 
    )
    def test_get_answers_in_questions(self, driver, order_data, locator):
        order_page = OrderPage(driver)
        order_page.go_to_url(main_url)
        order_page.scroll_to_element(locator)
        order_page.find_element_with_wait(locator) 
        order_page.click_to_element(locator)
        order_page.set_info(order_data)

        assert order_page.check_order() == "Посмотреть статус"

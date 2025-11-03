from url import *
import allure
from pages.switch_page import SwitchPage




class TestSwitchPage:
    @allure.title('Тест на проверку редиректа на главную страницу Самоката')
    def test_click_to_scooter(self, driver):
        switch_page = SwitchPage(driver)
        switch_page.go_to_url(order_url)
        element = switch_page.click_to_scooter()

        assert element.is_displayed()
    
    @allure.title('Тест на проверку редиректа на страницу Яндекса')
    def test_click_to_yandex(self, driver):
        switch_page = SwitchPage(driver)
        switch_page.go_to_url(main_url)
        element = switch_page.click_to_yandex()

        assert element.is_displayed()    

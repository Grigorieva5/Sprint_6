import pytest
from data import *
from pages.main_page import MainPage
from url import *
import allure


class TestMainPage:
    @allure.title('Тест на проверку вопроса {num}')
    @pytest.mark.parametrize('num', [0, 1, 2, 3, 4, 5, 6, 7])
    def test_get_answers_in_questions(self, num, driver):
        main_page = MainPage(driver)
        main_page.go_to_url(main_url)

        assert main_page.check_answer(num) == answers_data[num] 


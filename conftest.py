import pytest
from selenium.webdriver.firefox.options import Options
from selenium import webdriver


@pytest.fixture
def driver():
    options = Options()
    driver = webdriver.Firefox(options=options)
  
    yield driver                 # передаем в тест
    driver.quit()               # закрываем после теста

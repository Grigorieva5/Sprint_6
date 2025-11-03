from selenium.webdriver.support import expected_conditions
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url):
        self.driver.get(url)

    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    def click_to_element(self, some):
        self.wait.until(expected_conditions.element_to_be_clickable(some))
        self.driver.find_element(*some).click()

    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)   

    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text

    def format_locators(self, locators_1, num):
        method, locator = locators_1
        locator = locator.format(num)
        return method, locator
    
    def scroll_to_element(self, locator):
        found_element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", found_element)
        return found_element
    
    def switch_to_window(self):
        # Переключение на последнюю вкладку
        self.driver.switch_to.window(self.driver.window_handles[-1])



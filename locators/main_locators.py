from selenium.webdriver.common.by import By

class MainPageLocators:
    QUESTIONS_BUTTON = By.ID, "accordion__heading-{}"
    EIGHTH_QUESTION_BUTTON = By.ID, "accordion__heading-7"
    ANSWER_TEXT = By.ID, "accordion__panel-{}"

    ORDER_BUTTON_UP = By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and not(contains(@class, 'Button_Middle__1CSJM'))]"
    ORDER_BUTTON_DOWN = By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and contains(@class, 'Button_Middle__1CSJM')]"
   # локатор элемента текста "Привезём его прямо к вашей двери,"
    SLOGAN_TEXT = By.XPATH, ".//div[text() ='Привезём его прямо к вашей двери,']"

from selenium.webdriver.common.by import By

class OrderPageLocators:
    # локатор поля «Имя»
    NAME_FIELD = By.XPATH, "//input[@placeholder='* Имя']"
    # локатор поля «Фамилия»
    SURNAME_FIELD = By.XPATH, "//input[@placeholder='* Фамилия']"
    # локатор поля «Адрес: куда привезти заказ»
    ADDRESS_FIELD = By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"
    # локатор поля «Станция метро»
    STATION_DROPTOWN = By.XPATH, "//input[@placeholder='* Станция метро']"
    # локатор выбора станции метро
    METRO_STATION = By.XPATH, "//div[@class='select-search__select']//button"
    # локатор поля «Телефон: на него позвонит курьер»
    PHONE_FIELD = By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"
    # локатор кнопки «Далее»
    NEXT_BUTTON = By.XPATH, "//button[text()='Далее']"
    # локатор поля «Когда привезти самокат»
    DATE_FIELD = By.XPATH, "//input[@placeholder='* Когда привезти самокат']"
    # локатор поля «Срок аренды»
    PERIOD_FIELD = By.XPATH, "//div[text()='* Срок аренды']"
    # локатор выбора срока аренды 
    RENTAL_PERIOD = By.CLASS_NAME, "Dropdown-option"
    # локатор цвета самоката
    COLOR_BLACK = By.ID, "black"
    # локатор поля «Комментарий для курьера»
    COMMENT_FIELD = By.XPATH, "//input[@placeholder='Комментарий для курьера']"
    # локатор кнопки «Заказать»
    ORDER_BUTTON = By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']"
    # локатор кнопки «Да» в попапе "Хотите оформить заказ?"
    YES_BUTTON = By.XPATH, "//button[text()='Да']"
    # локатор кнопки «Посмотреть статус» в попапе "Заказ оформлен"
    VIEW_STATUS_BUTTON = By.XPATH, "//button[text()='Посмотреть статус']"
    # локатор попапа Хотите оформить заказ?
    CONFIRM_MODAL = By.XPATH, "//div[contains(text(), 'Хотите оформить заказ?')]"
    # локатор попапа Заказ оформлен
    SUCCESS_MODAL = By.XPATH, "//div[contains(text(), 'Заказ оформлен')]"
    # локатор лого Самокат
    SCOOTER_BUTTON = By.XPATH, ".//a[@class='Header_LogoScooter__3lsAR']"
    # локатор лого Яндекс
    YANDEX_BUTTON = By.XPATH, ".//a[@class='Header_LogoYandex__3TSOI']"
    
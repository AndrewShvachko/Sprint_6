from selenium.webdriver.common.by import By


class MainPageLocators:

    ORDER_BUTTON_TOP = (By.XPATH, "//button[contains(@class, 'Button_Button') and contains(text(), 'Заказать')]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[contains(@class, 'Button_Button') and contains(text(), 'Заказать')])[2]")

    SCOOTER_LOGO = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    YANDEX_LOGO = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")


    FAQ_SECTION = (By.CLASS_NAME, "Home_FAQ__3uVm4")

    FAQ_ITEMS = (By.CSS_SELECTOR, ".accordion__item")
    FAQ_QUESTIONS = (By.CSS_SELECTOR, ".accordion__button")
    FAQ_ANSWERS = (By.CSS_SELECTOR, ".accordion__panel")
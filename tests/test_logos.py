import allure
from selenium.webdriver.support.ui import WebDriverWait 
from data.test_data import TestData


@allure.feature('Логотипы')
class TestLogos:
    @allure.title('Проверка логотипа Самоката')
    def test_scooter_logo(self, open_main_page):
        main_page = open_main_page()
        main_page.click_scooter_logo()
        assert main_page.driver.current_url == TestData.BASE_URL

    @allure.title('Проверка логотипа Яндекса')
    def test_yandex_logo(self, open_main_page):
        main_page = open_main_page()
        main_page.click_yandex_logo()
        main_page.driver.switch_to.window(main_page.driver.window_handles[-1])
        WebDriverWait(main_page.driver, 10).until(
        lambda d: d.current_url.startswith(TestData.YANDEX_DZEN_URL)
    )
        assert main_page.driver.current_url.startswith(TestData.YANDEX_DZEN_URL)
        main_page.driver.close()
        
                 
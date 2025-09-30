import allure
from data.test_data import TestData





@allure.feature('Логотипы')
class TestLogos:
    @allure.title('Проверка логотипа Самоката')
    def test_scooter_logo(self, open_main_page):
        main_page = open_main_page
        main_page.click_scooter_logo()
        assert main_page.get_current_url() == TestData.BASE_URL
        
       
       

    @allure.title('Проверка логотипа Яндекса')
    def test_yandex_logo(self, open_main_page):
        main_page = open_main_page
        initial_windows_count = main_page.get_window_handles_count()
        main_page.click_yandex_logo()
        main_page.wait_for_new_window(initial_windows_count)
        main_page.switch_to_new_window() 
        current_url = main_page.get_current_url()
        assert "dzen.ru" in current_url, f"URL {current_url} не содержит dzen.ru"
        main_page.close_current_window()
       

                 
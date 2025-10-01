import pytest
import allure
from data.test_data import TestData
from pages.main_page import MainPage
from pages.order_page import OrderPage



@allure.feature('Заказ самоката')
class TestOrder:
    @pytest.mark.parametrize('order_data', TestData.ORDER_DATA)
    @allure.title('Полный флоу заказа: {order_data[name]} {order_data[last_name]}') 
    def test_successful_order_flow(self, driver, order_data):        
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        with allure.step("Открываем главную страницу"):
            main_page.open_url(TestData.BASE_URL)

        with allure.step('Нажимаем верхнюю кнопку "Заказать"'):
           main_page.click_order_button('top')

        with allure.step('Заполняем форму заказа'):
            order_page.complete_order_flow(order_data)

        with allure.step('Проверяем успешное оформление заказа'):
            assert order_page.is_order_successful(), "Заказ не был выполнен успешно"

    @allure.title('Проверка работы обеих кнопок "Заказать"')
    def test_order_buttons_redirect(self, driver):        
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        for button_type in ['top', 'bottom']:
            with allure.step(f"Проверяем {button_type} кнопку"):
                with allure.step("Открываем главную страницу"):
                    main_page.open_url(TestData.BASE_URL)                                   
                with allure.step(f"Нажимаем {button_type} кнопку 'Заказать'"):
                    main_page.click_order_button(button_type)
                with allure.step("Проверяем что открылась форма заказа"):
                    assert order_page.is_element_visible(order_page.locators.NAME_INPUT), \
                        f"Форма заказа не открылась после нажатия {button_type} кнопки"
                        

                                                                                             
                        
        


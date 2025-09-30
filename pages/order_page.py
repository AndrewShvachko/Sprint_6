import allure
from .base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = OrderPageLocators()

    @allure.step('Выбираем станцию метро: {station_name}')
    def select_metro_station(self, station_name):
        self.click_element(self.locators.METRO_INPUT)
        stations = self.find_elements(self.locators.METRO_STATION_OPTION)       
        for station in stations:
            if station_name in station.text:
                station.click()
                return
        raise ValueError(f"Станция метро '{station_name}' не найдена")

    @allure.step('Выбираем период аренды: {period}')
    def select_rental_period(self, period):
        self.click_element(self.locators.RENTAL_PERIOD)
        options = self.wait_for_elements(self.locators.RENTAL_OPTIONS, timeout=15)        
        for option in options:
            if period.lower() in option.text.lower():
                option.click()
                return
        raise ValueError(f"Период '{period}' не найден")    

                                      
    @allure.step('Устанавливаем дату доставки: {date}')
    def set_delivery_date(self, date):
        date_input = self.find_element(self.locators.DATE_INPUT)
        date_input.clear()
        date_input.send_keys(date)
        comment_field = self.find_element(self.locators.COMMENT_INPUT)
        self.driver.execute_script("arguments[0].click();", comment_field)

    @allure.step('Заполняем персональную информацию')
    def fill_personal_info(self, name, last_name, address, metro_station, phone):
        self.input_text(self.locators.NAME_INPUT, name)
        self.input_text(self.locators.LAST_NAME_INPUT, last_name)
        self.input_text(self.locators.ADDRESS_INPUT, address)
        self.select_metro_station(metro_station)
        self.input_text(self.locators.PHONE_INPUT, phone)
        self.click_element(self.locators.NEXT_BUTTON)
        self.wait_for_element_visible(self.locators.DATE_INPUT)


        
    @allure.step('Заполняем информацию об аренде')
    def fill_rental_info(self, date, period, color, comment):         
         self.select_rental_period(period)         
         if color == "black":
            self.click_element(self.locators.COLOR_BLACK)
         else:
            self.click_element(self.locators.COLOR_GREY)

         self.input_text(self.locators.COMMENT_INPUT, comment)
         self.set_delivery_date(date)
         self.click_element(self.locators.ORDER_BUTTON)
         self.wait_for_element_visible(self.locators.CONFIRM_MODAL)

    @allure.step('Подтверждаем заказ')
    def confirm_order(self):
        self.click_element(self.locators.CONFIRM_BUTTON)
        self.wait_for_element_visible(self.locators.SUCCESS_MESSAGE)

    @allure.step('Выполняем полный флоу заказа')
    def complete_order_flow(self, order_data):
        self.fill_personal_info(
            order_data['name'],
            order_data['last_name'],
            order_data['address'],
            order_data['metro'],
            order_data['phone']
        )
        
        self.fill_rental_info(
            order_data['date'],
            order_data['period'],
            order_data['color'],
            order_data['comment']
        )   
        
        self.confirm_order()

    @allure.step('Проверяем успешность заказа')
    def is_order_successful(self):
        try:
            return self.is_element_visible(self.locators.SUCCESS_MESSAGE)
        except:
            return False





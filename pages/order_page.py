from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from .base_page import BasePage
from locators.order_page_locators import OrderPageLocators



class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = OrderPageLocators()


    def select_metro_station(self, station_name):
        self.click_element(self.locators.METRO_INPUT)
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(self.locators.METRO_DROPDOWN))      
        stations = self.find_elements(self.locators.METRO_STATION_OPTION)
        for station in stations:
            if station_name in station.text:
                station.click()
                return
        raise ValueError(f"Станция метро '{station_name}' не найдена")


    def select_rental_period(self, period):
        self.click_element(self.locators.RENTAL_PERIOD)
        options = WebDriverWait(self.driver, 15).until(
        EC.presence_of_all_elements_located(self.locators.RENTAL_OPTIONS)
    )
        for option in options:
            if period.lower() in option.text.lower():
                option.click()
                return
        raise ValueError(f"Период '{period}' не найден")    

                                      

    def set_delivery_date(self, date):
        date_input = self.find_element(self.locators.DATE_INPUT)
        date_input.clear()
        date_input.send_keys(date)
        comment_field = self.find_element(self.locators.COMMENT_INPUT)
        self.driver.execute_script("arguments[0].click();", comment_field)


    def fill_personal_info(self, name, last_name, address, metro_station, phone):
        self.input_text(self.locators.NAME_INPUT, name)
        self.input_text(self.locators.LAST_NAME_INPUT, last_name)
        self.input_text(self.locators.ADDRESS_INPUT, address)
        self.select_metro_station(metro_station)
        self.input_text(self.locators.PHONE_INPUT, phone)
        self.click_element(self.locators.NEXT_BUTTON)
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.locators.DATE_INPUT)
        )
        

    def fill_rental_info(self, date, period, color, comment):         
         self.select_rental_period(period)         
         if color == "black":
            self.click_element(self.locators.COLOR_BLACK)
         else:
            self.click_element(self.locators.COLOR_GREY)

         self.input_text(self.locators.COMMENT_INPUT, comment)
         self.set_delivery_date(date)
         self.click_element(self.locators.ORDER_BUTTON)
         WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.locators.CONFIRM_MODAL)
        )


    def confirm_order(self):
        self.click_element(self.locators.CONFIRM_BUTTON)
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.locators.SUCCESS_MESSAGE)
        )
        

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


    def is_order_successful(self):
        try:
            return self.is_element_visible(self.locators.SUCCESS_MESSAGE)
        except:
            return False




         








    

        


        
        


    

         

import allure
from .base_page import BasePage
from locators.main_page_locators import MainPageLocators



class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators()

    @allure.step('Нажимаем верхнюю кнопку "Заказать"')
    def click_top_order_button(self):
        self.click_element(self.locators.ORDER_BUTTON_TOP)

    @allure.step('Нажимаем логотип Самоката')
    def click_scooter_logo(self):
        self.click_element(self.locators.SCOOTER_LOGO)

    @allure.step('Нажимаем логотип Яндекса')
    def click_yandex_logo(self):
        self.click_element(self.locators.YANDEX_LOGO)  

    @allure.step('Прокручиваем страницу вниз и нажимаем нижнюю кнопку "Заказать"')
    def click_bottom_order_button(self):
        self.scroll_to_bottom()
        self.wait_for_clickable(self.locators.ORDER_BUTTON_BOTTOM)
        self.click_element(self.locators.ORDER_BUTTON_BOTTOM)
         
    @allure.step('Прокручиваем к разделу FAQ')
    def scroll_to_faq(self):             
        self.scroll_to_element(self.locators.FAQ_SECTION)
        self.wait_for_element_visible(self.locators.FAQ_SECTION)    
                   

    @allure.step('Нажимаем на вопрос FAQ с индексом {index}')
    def click_faq_question(self, index):
        self.scroll_to_faq()  
        questions = self.find_elements(self.locators.FAQ_QUESTIONS)
        if index < len(questions):           
            questions[index].click()
            answers = self.find_elements(self.locators.FAQ_ANSWERS)
            if index < len(answers):
                self.wait_for_element_displayed(answers[index])          
        else:
            raise ValueError(f"Вопрос с индексом {index} не найден")            
                                                                        
        

    @allure.step('Получаем текст ответа FAQ с индексом {index}')    
    def get_faq_answer_text(self, index):        
        answers = self.find_elements(self.locators.FAQ_ANSWERS)
        return answers[index].text if index < len(answers) else None    
    
    
    @allure.step('Проверяем видимость ответа FAQ с индексом {index}')
    def is_faq_answer_visible(self, index):
        answers = self.find_elements(self.locators.FAQ_ANSWERS)
        return answers[index].is_displayed() if index < len(answers) else False
        
    
    @allure.step('Нажимаем кнопку "Заказать" ({button_type})')
    def click_order_button(self, button_type='top'):
        if button_type == 'top':
            self.click_top_order_button()
        else:
            self.click_bottom_order_button()    
        

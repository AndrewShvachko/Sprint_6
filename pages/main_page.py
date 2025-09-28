from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from .base_page import BasePage
from locators.main_page_locators import MainPageLocators



class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators()

    def click_top_order_button(self):
        self.click_element(self.locators.ORDER_BUTTON_TOP)

    def click_scooter_logo(self):
        self.click_element(self.locators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        self.click_element(self.locators.YANDEX_LOGO)  


    def click_bottom_order_button(self):
         self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
         WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.locators.ORDER_BUTTON_BOTTOM))
         self.click_element(self.locators.ORDER_BUTTON_BOTTOM)   


    def scroll_to_faq(self):
        faq_section = self.find_element(self.locators.FAQ_SECTION)        
        self.driver.execute_script("arguments[0].scrollIntoView();", faq_section)
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.locators.FAQ_SECTION))
        

    def is_faq_section_visible(self):
        self.scroll_to_faq()
        return self.is_element_visible(self.locators.FAQ_SECTION)

    def click_faq_question(self, index):
        self.scroll_to_faq()  
        questions = self.find_elements(self.locators.FAQ_QUESTIONS)
        if index < len(questions):           
            questions[index].click()
            WebDriverWait(self.driver, 3).until(lambda driver: self.is_faq_answer_visible(index))                                        
        else:
            raise ValueError(f"Вопрос с индексом {index} не найден")
        
    def get_faq_answer_text(self, index):        
        answers = self.find_elements(self.locators.FAQ_ANSWERS)
        return answers[index].text if index < len(answers) else None    
    
    def is_faq_answer_visible(self, index):
        answers = self.find_elements(self.locators.FAQ_ANSWERS)
        return answers[index].is_displayed() if index < len(answers) else False
    

    def click_order_button(self, button_type='top'):
        if button_type == 'top':
            self.click_top_order_button()
        else:
            self.click_bottom_order_button()    
        




    
    

    
    
    
        
    
   
                             

    
         
                
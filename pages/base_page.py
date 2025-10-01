from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure



class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step('Находим элемент {locator}')
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step('Находим элементы {locator}')
    def find_elements(self, locator):
        return self.driver.find_elements(*locator) 


    @allure.step('Кликаем на элемент {locator}')
    def click_element(self, locator):
        element = self.find_element(locator)
        element.click()

    @allure.step('Вводим текст "{text}" в элемент {locator}')
    def input_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text) 
    

    @allure.step('Проверяем видимость элемента {locator}')
    def is_element_visible(self, locator):
        try:
            return self.find_element(locator).is_displayed()
        except:
            return False         
    
    
    @allure.step('Ждем появление элементов {locator}')
    def wait_for_elements(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )
    
    @allure.step('Ждем видимость элемента {locator}')
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    @allure.step('Ждем пока элемент станет видимым')
    def wait_for_element_displayed(self, element, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
        lambda driver: element.is_displayed()
    )


    @allure.step('Ждем пока элемент станет кликабельным')
    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )


    @allure.step('Открываем URL: {url}')
    def open_url(self, url):
        self.driver.get(url)

    @allure.step('Получаем текущий URL')
    def get_current_url(self):
        return self.driver.current_url  
    
    @allure.step('Получаем количество открытых окон')
    def get_window_handles_count(self):
        return len(self.driver.window_handles)
    
    @allure.step('Ждем пока количество окон станет больше {initial_count}')
    def wait_for_new_window(self, initial_count, timeout=20):
        WebDriverWait(self.driver, timeout).until(
        lambda driver: len(driver.window_handles) > initial_count
    )

    @allure.step('Ждем загрузки страницы')
    def wait_for_page_loaded(self, timeout=10):        
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

    @allure.step('Переключаемся на новую вкладку')
    def switch_to_new_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])
        self.wait_for_page_loaded()

    @allure.step('Закрываем текущую вкладку и переключаемся на основную')
    def close_current_window(self):
        self.driver.close()
        self.driver.switch_to.window(self.driver.window_handles[0])    

    @allure.step('Прокручиваем страницу вниз')
    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    @allure.step('Прокручиваем к элементу {locator}')
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Выполняем JavaScript клик на элементе {locator}')
    def js_click(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)       
        
           
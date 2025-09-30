import pytest
from selenium import webdriver
from pages.main_page import MainPage
from data.test_data import TestData


@pytest.fixture
def driver():   
    driver = webdriver.Firefox()  
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def main_page(driver):    
    return MainPage(driver)


@pytest.fixture
def open_main_page(driver):    
    from pages.main_page import MainPage
    main_page = MainPage(driver)
    main_page.open_url(TestData.BASE_URL)  
    return main_page
import pytest
import allure
from data.test_data import TestData



@allure.feature('FAQ - Параметризованные тесты')
class TestFAQParametrized:
     
     FAQ_TEST_DATA = [
    (0, "Стоимость аренды", "400 рублей"),
    (1, "Несколько самокатов", "один заказ — один самокат"),
    (2, "Расчет времени аренды", "Допустим, вы оформляете заказ"),  
    (3, "Заказ на сегодня", "завтрашнего дня"),
    (4, "Возврат самоката", "1010"),
    (5, "Зарядка самоката", "зарядкой"),
    (6, "Отмена заказа", "пока самокат не привезли"),  
    (7, "Доставка за МКАД", "Московской области")
    ]
     
     @pytest.mark.parametrize('question_index, question_name, expected_keyword', FAQ_TEST_DATA)
     @allure.title('Проверка вопроса: {question_name}')
     def test_faq_question(self, open_main_page, question_index, question_name, expected_keyword):
           main_page = open_main_page()

           with allure.step(f'Нажимаем на вопрос "{question_name}"'):            
            main_page.click_faq_question(question_index)

           with allure.step('Проверяем текст ответа'):
            actual_answer = main_page.get_faq_answer_text(question_index)
            expected_answer = TestData.FAQ_DATA[question_index]

            assert actual_answer == expected_answer, \
                f"Ожидался ответ: {expected_answer}, но получен: {actual_answer}"
            
            assert expected_keyword in actual_answer, \
                f"Ключевое слово '{expected_keyword}' не найдено в ответе"
            
            with allure.step('Проверяем видимость ответа'):
               assert main_page.is_faq_answer_visible(question_index), \
                "Ответ не отображается после клика на вопрос"
               
                

    
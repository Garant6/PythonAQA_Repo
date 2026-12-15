import allure
from selenium import webdriver
from lesson_10.page_calc import Calc_page


@allure.title("Тестирование калькулятора")
@allure.severity("critical")
@allure.feature("Calc")
@allure.description("Автотест с применением PageObject")
def test_calc2():

    with allure.step("Создание переменной"):
        driver = webdriver.Chrome()

    with allure.step("Присвоение класса"):
        calc_T = Calc_page(driver)

    with allure.step("Открытие калькулятора"):
        calc_T.open_calc()

    with allure.step("Установка задержки"):
        calc_T.delay_in(driver)

    with allure.step("Ввод значений"):
        calc_T.calc_test(driver)

    with allure.step("Прверка правильности подчсёта"):
        calc_T.calc_assert(driver)

    with allure.step("Закрытие браузера"):
        driver.quit()

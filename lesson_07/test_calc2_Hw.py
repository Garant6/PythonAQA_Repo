from selenium import webdriver
from test_lesson_07.page_calc import Calc_page


def test_calc2():
    driver = webdriver.Chrome()

    calc_T = Calc_page(driver)

    calc_T.open_calc()

    calc_T.delay_in(driver)

    calc_T.calc_test(driver)

    calc_T.calc_assert(driver)

    driver.quit()

import allure
from lesson_10.page_store import Main_page_store
# from test_lesson_07.page_store import Cart_page_store



# driver = webdriver.Firefox()
@allure.step("Проведение тестирования")
def test_mainPage_store(driver):
    store = Main_page_store(driver)
    store.open_store()
    store.store_auth()
    store.assemb_cart()

# def test_cartPage_store(driver):
    # store = Main_page_store(driver)
    # store.store_auth()
    store.check_cart()
    store.filling_form()
    store.total_sum()

    with allure.step("Присвоение суммы к переменной total"):
        total = store.total_sum()

    with allure.step("Сравнение итоговой суммы и правильного ответа"):
        assert total[7:] == "$58.29"

# def test_cartPage_store(driver):
#     store = Cart_page_store(driver)
#     store.check_cart()
#     store.filling_form()
#     store.total_sum()

#     assert Cart_page_store.total_sum.total.text[7:] == "$58.29"

# driver.quit()

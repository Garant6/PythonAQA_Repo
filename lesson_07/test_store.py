from test_lesson_07.page_store import Main_page_store
# from test_lesson_07.page_store import Cart_page_store



# driver = webdriver.Firefox()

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

    total = store.total_sum()

    assert total[7:] == "$58.29"

# def test_cartPage_store(driver):
#     store = Cart_page_store(driver)
#     store.check_cart()
#     store.filling_form()
#     store.total_sum()

#     assert Cart_page_store.total_sum.total.text[7:] == "$58.29"

# driver.quit()

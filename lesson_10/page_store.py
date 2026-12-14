import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Main_page_store:

    USER_NAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    BUTTON_LOGIN = (By.ID, "login-button")
    BUTTON_CHECKOUT = (By.ID, "checkout")


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.title("Открытие сайта магазина")
    def open_store(self) -> None:
        self.driver.get("https://www.saucedemo.com/")

    @allure.title("Аутентификация")
    @allure.description("Ввод тестовых логина и пароля")
    @allure.severity("Critical")
    @allure.feature("Form")
    def store_auth(self) -> None:

        self.wait.until(EC.element_to_be_clickable(
            self.USER_NAME
        )).send_keys("standard_user")

        self.wait.until(EC.element_to_be_clickable(
            self.PASSWORD
        )).send_keys("secret_sauce")

        self.wait.until(EC.element_to_be_clickable(
            self.BUTTON_LOGIN
        )).click()

    @allure.title("Заполнение корзины")
    @allure.description("Сбор тестовых товаров в корзину")
    @allure.severity("Critical")
    @allure.feature("Cart")
    def assemb_cart(self) -> None:

        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )).click()
    
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
        )).click()
    
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-onesie")
        )).click()

# class Cart_page_store:

    BUTTON_CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    TOTAL_LABEL = (By.CSS_SELECTOR, ".summary_total_label")
    FF_FIRST_NAME = (By.ID, "first-name")
    FF_LAST_NAME = (By.ID, "last-name")
    FF_POSTAL_CODE = (By.ID, "postal-code")
    FF_BUTTON_CONTINUE = (By.ID, "continue")


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.title("Проверка корзины")
    @allure.description("Проверка наполненности корзины")
    @allure.severity("Critical")
    @allure.feature("Cart")
    def check_cart(self) -> None:

        self.wait.until(EC.element_to_be_clickable(
            self.BUTTON_CART_LINK
        )).click()

        self.wait.until(EC.element_to_be_clickable(
            self.BUTTON_CHECKOUT
        )).click()

    @allure.title("Заполнение формы")
    @allure.description("Указание в форму тестовых даныых")
    @allure.severity("Critical")
    @allure.feature("Form")
    def filling_form(self) -> None:

        self.wait.until(EC.element_to_be_clickable(
            self.FF_FIRST_NAME
        )).send_keys("Islam")

        self.wait.until(EC.element_to_be_clickable(
            self.FF_LAST_NAME
        )).send_keys("Garant")

        self.wait.until(EC.element_to_be_clickable(
            self.FF_POSTAL_CODE
        )).send_keys("47563")

        self.wait.until(EC.element_to_be_clickable(
            self.FF_BUTTON_CONTINUE
        )).click()

    @allure.title("Итоговая сумма")
    @allure.description("Счёт итоговой суммы")
    @allure.severity("Normal")
    @allure.feature("Cash")
    def total_sum(self) -> str:

        total = self.driver.find_element(*self.TOTAL_LABEL)
        return total.text




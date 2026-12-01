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

    def open_store(self):
        self.driver.get("https://www.saucedemo.com/")

    def store_auth(self):

        self.wait.until(EC.element_to_be_clickable(
            self.USER_NAME
        )).send_keys("standard_user")

        self.wait.until(EC.element_to_be_clickable(
            self.PASSWORD
        )).send_keys("secret_sauce")

        self.wait.until(EC.element_to_be_clickable(
            self.BUTTON_LOGIN
        )).click()

    def assemb_cart(self):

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

    def check_cart(self):

        self.wait.until(EC.element_to_be_clickable(
            self.BUTTON_CART_LINK
        )).click()

        self.wait.until(EC.element_to_be_clickable(
            self.BUTTON_CHECKOUT
        )).click()

    def filling_form(self):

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

    def total_sum(self):

        total = self.driver.find_element(*self.TOTAL_LABEL)
        return total.text




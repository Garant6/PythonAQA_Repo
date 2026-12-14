import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Calc_page:

    DELAY_INPUT = (By.ID, "delay")
    BUTTON_7 = (By.XPATH, "//span[text()='7']")
    BUTTON_PLUS = (By.XPATH, "//span[text()='+']")
    BUTTON_8 = (By.XPATH, "//span[text()='8']")
    BUTTON_EQ = (By.XPATH, "//span[text()='=']")
    OUTPUT_FIELD = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.title("Открытие калькулятора")
    def open_calc(self) -> None:
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    @allure.title("Редактирование задержки")
    @allure.description("Выставляет задержку перед подсчётом выражения")
    def delay_in(self, driver) -> None:
        delay = self.wait.until(EC.element_to_be_clickable(
            self.DELAY_INPUT
        ))
        delay.click()
        delay.clear()
        delay.send_keys("45")

    @allure.title("Ввод значений")
    def calc_test(self, driver) -> None:
        btn_7 = self.driver.find_element(*self.BUTTON_7)
        btn_7.click()

        btn_sum = self.driver.find_element(*self.BUTTON_PLUS)
        btn_sum.click()

        btn_8 = self.driver.find_element(*self.BUTTON_8)
        btn_8.click()

        btn_eq = self.driver.find_element(*self.BUTTON_EQ)
        btn_eq.click()           

    @allure.title("Проверка решения")
    def calc_assert(self, driver) -> None:
        WebDriverWait(driver, 50).until(
            EC.text_to_be_present_in_element(self.OUTPUT_FIELD, "15")
        )

        result_field = driver.find_element(*self.OUTPUT_FIELD)

        assert result_field.text == "15"

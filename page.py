from selenium.webdriver.common.by import By
import time

class UrbanRoutesPage:
    FROM_LOCATOR = (By.ID, 'from')
    TO_LOCATOR = (By.ID, 'to')
    PERSONAL_OPTION_LOCATOR = (By.XPATH, '//div[text()="Personal"]')
    TAXI_ICON_LOCATOR = (By.XPATH, '(//img[@src="/static/media/taxi-active.b0be3054.svg"])')
    CALL_TAXI_BUTTON_LOCATOR = (By.XPATH, '//button[@class="button round"]')
    COMFORT_LOCATOR = (By.XPATH, '//div[contains(@class,"tcard-title") and contains(text(), "Comfort")]')
    PHONE_NUMBER_LOCATOR = (By.XPATH, '//div[@class="np-button"]')
    POPUP_PHONE_NUMBER_LOCATOR = (By.ID, 'phone')
    NEXT_BUTTON_LOCATOR = (By.XPATH, '//button[contains(@class, "button full") and contains(text(), "Próximo")]')
    FILL_CODE_LOCATOR = (By.ID, 'code')
    CONFIRM_BUTTON_LOCATOR = (By.XPATH, '//button[contains(@class, "button full") and contains(text(), "Confirmar")]')
    PAYMENT_METHOD_LOCATOR = (By.XPATH,'//div[contains(@class, "pp-button filled")]')
    ADD_CARD_LOCATOR = (By.XPATH,'//div[contains(@class, "pp-title") and contains(text(), "Adicionar cartão")]')
    FILL_CARD_NUMBER_LOCATOR = (By.ID, 'number')
    FILL_CARD_CODE_LOCATOR = (By.XPATH, '//input[contains(@class, "card-input")]')
    CLICK_ELSEWHERE_LOCATOR = (By.XPATH,'//div[contains(@class, "head") and contains(., "Adicionar um cartão")]')
    ADD_CARD_BUTTON_LOCATOR = (By.XPATH, '//button[contains(text(), "Adicionar")]')
    SEND_COMMENT_LOCATOR = (By.ID, 'comment')
    ADD_BLANKETS_LOCATOR = (By.XPATH, '//div[(@class="r-sw-container") and (contains(., "Cobertor e lençóis"))]//input[@class="switch-input"]')
    BLANKETS_SWITCH_LOCATOR = (By.XPATH, '//input[contains(@class, "switch-input")]')
    ADD_ICECREAM_BUTTON_LOCATOR = (By.XPATH, '//div[(@class="r-counter-container") and (contains(., "Sorvete"))]//div[@class="counter-plus"]')
    CONFIRM_ORDER_BUTTON_LOCATOR = (By.XPATH, '//button[@class="smart-button"]')

    def __init__(self, driver):
        self.driver = driver

    def enter_from_location(self, from_text):
        time.sleep(2)
        self.driver.find_element(*self.FROM_LOCATOR).send_keys(from_text)

    def enter_to_location(self, to_text):
        self.driver.find_element(*self.TO_LOCATOR).send_keys(to_text)

    def click_personal_option(self):
        self.driver.find_element(*self.PERSONAL_OPTION_LOCATOR).click()

    def click_taxi_option(self):
        self.driver.find_element(*self.TAXI_ICON_LOCATOR).click()

    def click_call_taxi_button(self):
        self.driver.find_element(*self.CALL_TAXI_BUTTON_LOCATOR).click()

    def click_comfort_option(self):
        self.driver.find_element(*self.COMFORT_LOCATOR).click()

    def click_phone_number(self):
        self.driver.find_element(*self.PHONE_NUMBER_LOCATOR).click()

    def enter_popup_phone_number(self, phone_text):
        self.driver.find_element(*self.POPUP_PHONE_NUMBER_LOCATOR).send_keys(phone_text)

    def click_next_button(self):
        self.driver.find_element(*self.NEXT_BUTTON_LOCATOR).click()

    def enter_phone_code(self, code_text):
        self.driver.find_element(*self.FILL_CODE_LOCATOR).send_keys(code_text)

    def click_confirm_button(self):
        self.driver.find_element(*self.CONFIRM_BUTTON_LOCATOR).click()

    def click_pay_method(self):
        self.driver.find_element(*self.PAYMENT_METHOD_LOCATOR).click()

    def click_add_card(self):
        self.driver.find_element(*self.ADD_CARD_LOCATOR).click()

    def enter_card_number(self, number_text):
        self.driver.find_element(*self.FILL_CARD_NUMBER_LOCATOR).send_keys(number_text)

    def enter_card_code(self, card_code_text):
        self.driver.find_element(*self.FILL_CARD_CODE_LOCATOR).send_keys(card_code_text)

    def click_elsewhere(self):
        self.driver.find_element(*self.CLICK_ELSEWHERE_LOCATOR).click()

    def click_add_card_button(self):
        self.driver.find_element(*self.ADD_CARD_BUTTON_LOCATOR).click()

    def enter_comment(self, comment_text):
        self.driver.find_element(*self.SEND_COMMENT_LOCATOR).send_keys(comment_text)

    def click_blankets_button(self):
        self.driver.find_element(*self.ADD_BLANKETS_LOCATOR).click()

    def is_blankets_switch(self):
        return self.driver.find_element(*self.BLANKETS_SWITCH_LOCATOR).is_selected()

    def click_icecream_button(self):
        self.driver.find_element(*self.ADD_ICECREAM_BUTTON_LOCATOR).click()

    def click_icecream_locator(self, times):
        for i in range(times):
            self.click_icecream_button()

    def click_confirm_order_button(self):
        self.driver.find_element(*self.CONFIRM_ORDER_BUTTON_LOCATOR).click()





from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    """Checkout Page Object"""
    
    # Locators
    SHIPPING_ADDRESS = (By.ID, "shippingAddress")
    CITY = (By.ID, "city")
    STATE = (By.ID, "state")
    ZIP_CODE = (By.ID, "zipCode")
    PHONE = (By.ID, "phone")
    SHIPPING_METHOD = (By.NAME, "shippingMethod")
    PAYMENT_METHOD = (By.NAME, "paymentMethod")
    CARD_NUMBER = (By.ID, "cardNumber")
    CARD_EXPIRY = (By.ID, "cardExpiry")
    CARD_CVV = (By.ID, "cardCVV")
    CARDHOLDER_NAME = (By.ID, "cardholderName")
    BILLING_ADDRESS_SAME = (By.ID, "billingAddressSame")
    BILLING_ADDRESS = (By.ID, "billingAddress")
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Place Order')]")
    ORDER_SUMMARY = (By.ID, "orderSummary")
    PROMO_CODE_FIELD = (By.ID, "promoCode")
    APPLY_PROMO_BUTTON = (By.XPATH, "//button[contains(text(), 'Apply')]")
    ORDER_CONFIRMATION = (By.CLASS_NAME, "order-confirmation")
    ORDER_NUMBER = (By.ID, "orderNumber")
    SUCCESS_MESSAGE = (By.XPATH, "//div[@class='success-message']")
    ERROR_MESSAGE = (By.XPATH, "//div[@class='error-message']")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Checkout Page initialized")
    
    def enter_shipping_address(self, address):
        """Enter shipping address"""
        self.send_keys(self.SHIPPING_ADDRESS, address)
        self.logger.info(f"Entered shipping address: {address}")
    
    def enter_city(self, city):
        """Enter city"""
        self.send_keys(self.CITY, city)
    
    def enter_state(self, state):
        """Enter state"""
        self.send_keys(self.STATE, state)
    
    def enter_zip_code(self, zip_code):
        """Enter zip code"""
        self.send_keys(self.ZIP_CODE, zip_code)
    
    def enter_phone(self, phone):
        """Enter phone number"""
        self.send_keys(self.PHONE, phone)
    
    def select_shipping_method(self, method):
        """Select shipping method"""
        options = self.find_elements(self.SHIPPING_METHOD)
        for option in options:
            if method.lower() in option.text.lower():
                option.click()
                self.logger.info(f"Selected shipping method: {method}")
                break
    
    def select_payment_method(self, method):
        """Select payment method"""
        options = self.find_elements(self.PAYMENT_METHOD)
        for option in options:
            if method.lower() in option.text.lower():
                option.click()
                self.logger.info(f"Selected payment method: {method}")
                break
    
    def enter_card_number(self, card_number):
        """Enter card number"""
        self.send_keys(self.CARD_NUMBER, card_number)
    
    def enter_card_expiry(self, expiry):
        """Enter card expiry date"""
        self.send_keys(self.CARD_EXPIRY, expiry)
    
    def enter_card_cvv(self, cvv):
        """Enter card CVV"""
        self.send_keys(self.CARD_CVV, cvv)
    
    def enter_cardholder_name(self, name):
        """Enter cardholder name"""
        self.send_keys(self.CARDHOLDER_NAME, name)
    
    def check_billing_address_same(self):
        """Check if billing address is same as shipping"""
        self.click_element(self.BILLING_ADDRESS_SAME)
        self.logger.info("Checked billing address same as shipping")
    
    def enter_billing_address(self, address):
        """Enter billing address"""
        self.send_keys(self.BILLING_ADDRESS, address)
    
    def fill_shipping_details(self, address, city, state, zip_code, phone):
        """Fill all shipping details"""
        self.enter_shipping_address(address)
        self.enter_city(city)
        self.enter_state(state)
        self.enter_zip_code(zip_code)
        self.enter_phone(phone)
        self.logger.info("Filled shipping details")
    
    def fill_payment_details(self, card_number, expiry, cvv, cardholder_name):
        """Fill all payment details"""
        self.enter_card_number(card_number)
        self.enter_card_expiry(expiry)
        self.enter_card_cvv(cvv)
        self.enter_cardholder_name(cardholder_name)
        self.logger.info("Filled payment details")
    
    def apply_promo_code(self, promo_code):
        """Apply promotional code"""
        self.send_keys(self.PROMO_CODE_FIELD, promo_code)
        self.click_element(self.APPLY_PROMO_BUTTON)
        self.logger.info(f"Applied promo code: {promo_code}")
    
    def place_order(self):
        """Place the order"""
        self.click_element(self.PLACE_ORDER_BUTTON)
        self.logger.info("Clicked place order button")
    
    def is_order_successful(self):
        """Check if order was placed successfully"""
        return self.is_element_visible(self.ORDER_CONFIRMATION)
    
    def get_order_number(self):
        """Get order number from confirmation"""
        if self.is_order_successful():
            return self.get_text(self.ORDER_NUMBER)
        return None
    
    def get_success_message(self):
        """Get success message"""
        if self.is_element_visible(self.SUCCESS_MESSAGE):
            return self.get_text(self.SUCCESS_MESSAGE)
        return None
    
    def get_error_message(self):
        """Get error message"""
        if self.is_element_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None

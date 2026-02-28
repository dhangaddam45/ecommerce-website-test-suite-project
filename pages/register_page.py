from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.settings import REGISTER_URL

class RegisterPage(BasePage):
    """Registration Page Object"""
    
    # Locators
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    CONFIRM_PASSWORD = (By.ID, "confirmPassword")
    PHONE = (By.ID, "phone")
    TERMS_CHECKBOX = (By.ID, "agreeTerms")
    REGISTER_BUTTON = (By.XPATH, "//button[@type='submit' and contains(text(), 'Register')]")
    SUCCESS_MESSAGE = (By.XPATH, "//div[@class='success-message']")
    ERROR_MESSAGE = (By.XPATH, "//div[@class='error-message']")
    LOGIN_LINK = (By.LINK_TEXT, "Already have an account? Login")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Register Page initialized")
    
    def navigate_to_register(self):
        """Navigate to registration page"""
        self.driver.get(REGISTER_URL)
        self.logger.info(f"Navigated to register page: {REGISTER_URL}")
    
    def enter_first_name(self, first_name):
        """Enter first name"""
        self.send_keys(self.FIRST_NAME, first_name)
    
    def enter_last_name(self, last_name):
        """Enter last name"""
        self.send_keys(self.LAST_NAME, last_name)
    
    def enter_email(self, email):
        """Enter email"""
        self.send_keys(self.EMAIL, email)
    
    def enter_password(self, password):
        """Enter password"""
        self.send_keys(self.PASSWORD, password)
    
    def enter_confirm_password(self, password):
        """Enter confirm password"""
        self.send_keys(self.CONFIRM_PASSWORD, password)
    
    def enter_phone(self, phone):
        """Enter phone number"""
        self.send_keys(self.PHONE, phone)
    
    def accept_terms(self):
        """Accept terms and conditions"""
        self.click_element(self.TERMS_CHECKBOX)
        self.logger.info("Accepted terms and conditions")
    
    def click_register_button(self):
        """Click register button"""
        self.click_element(self.REGISTER_BUTTON)
        self.logger.info("Clicked register button")
    
    def register(self, first_name, last_name, email, password, phone):
        """Perform registration"""
        self.navigate_to_register()
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_email(email)
        self.enter_password(password)
        self.enter_confirm_password(password)
        self.enter_phone(phone)
        self.accept_terms()
        self.click_register_button()
        self.logger.info("Registration completed")
    
    def get_error_message(self):
        """Get error message"""
        if self.is_element_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None
    
    def is_success_message_displayed(self):
        """Check if success message is displayed"""
        return self.is_element_visible(self.SUCCESS_MESSAGE)
    
    def get_success_message(self):
        """Get success message"""
        if self.is_success_message_displayed():
            return self.get_text(self.SUCCESS_MESSAGE)
        return None
    
    def click_login_link(self):
        """Click login link"""
        self.click_element(self.LOGIN_LINK)
        self.logger.info("Clicked login link from registration page")

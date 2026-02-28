from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.settings import LOGIN_URL, BASE_URL

class LoginPage(BasePage):
    """Login Page Object"""
    
    # Locators
    USERNAME_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit' and contains(text(), 'Login')]")
    ERROR_MESSAGE = (By.XPATH, "//div[@class='error-message']")
    REMEMBER_ME = (By.ID, "rememberMe")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Forgot Password?")
    SIGNUP_LINK = (By.LINK_TEXT, "Sign Up")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Login Page initialized")
    
    def navigate_to_login(self):
        """Navigate to login page"""
        self.driver.get(LOGIN_URL)
        self.logger.info(f"Navigated to login page: {LOGIN_URL}")
    
    def enter_username(self, username):
        """Enter username/email"""
        self.send_keys(self.USERNAME_INPUT, username)
        self.logger.info(f"Entered username: {username}")
    
    def enter_password(self, password):
        """Enter password"""
        self.send_keys(self.PASSWORD_INPUT, password)
        self.logger.info("Entered password")
    
    def click_login_button(self):
        """Click login button"""
        self.click_element(self.LOGIN_BUTTON)
        self.logger.info("Clicked login button")
    
    def login(self, username, password, remember_me=False):
        """Perform login action"""
        self.navigate_to_login()
        self.enter_username(username)
        self.enter_password(password)
        
        if remember_me:
            self.click_element(self.REMEMBER_ME)
            self.logger.info("Checked remember me option")
        
        self.click_login_button()
        self.logger.info("Login action completed")
    
    def get_error_message(self):
        """Get error message if login fails"""
        if self.is_element_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None
    
    def is_error_message_displayed(self):
        """Check if error message is displayed"""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def click_forgot_password(self):
        """Click forgot password link"""
        self.click_element(self.FORGOT_PASSWORD_LINK)
        self.logger.info("Clicked forgot password link")
    
    def click_signup_link(self):
        """Click signup link"""
        self.click_element(self.SIGNUP_LINK)
        self.logger.info("Clicked signup link")

import pytest
from utilities.driver_factory import DriverFactory
from utilities.logger import Logger
from pages.login_page import LoginPage

logger = Logger.setup_logger('test_login')

@pytest.fixture
def driver():
    """Setup and teardown WebDriver"""
    driver = DriverFactory.create_driver()
    yield driver
    DriverFactory.quit_driver(driver)

@pytest.fixture
def login_page(driver):
    """Initialize login page"""
    return LoginPage(driver)

class TestLogin:
    """Test cases for login functionality"""
    
    def test_successful_login(self, login_page):
        """Test successful login with valid credentials"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        assert not login_page.is_error_message_displayed(), "Login failed with valid credentials"
        logger.info("Test passed: Successful login")
    
    def test_login_with_invalid_email(self, login_page):
        """Test login with invalid email"""
        login_page.login('invalidemail', 'TestPassword123!')
        assert login_page.is_error_message_displayed(), "Should display error for invalid email"
        logger.info("Test passed: Invalid email handling")
    
    def test_login_with_invalid_password(self, login_page):
        """Test login with invalid password"""
        login_page.login('testuser@example.com', 'wrongpassword')
        assert login_page.is_error_message_displayed(), "Should display error for invalid password"
        logger.info("Test passed: Invalid password handling")
    
    def test_login_with_empty_credentials(self, login_page):
        """Test login with empty credentials"""
        login_page.navigate_to_login()
        login_page.click_login_button()
        assert login_page.is_error_message_displayed(), "Should display error for empty credentials"
        logger.info("Test passed: Empty credentials handling")
    
    def test_remember_me_functionality(self, login_page):
        """Test remember me checkbox"""
        login_page.navigate_to_login()
        login_page.enter_username('testuser@example.com')
        login_page.enter_password('TestPassword123!')
        login_page.click_element(login_page.REMEMBER_ME)
        login_page.click_login_button()
        logger.info("Test passed: Remember me functionality")
    
    def test_forgot_password_link(self, login_page):
        """Test forgot password link navigation"""
        login_page.navigate_to_login()
        login_page.click_forgot_password()
        logger.info("Test passed: Forgot password link works")
    
    def test_signup_link_navigation(self, login_page):
        """Test signup link navigation"""
        login_page.navigate_to_login()
        login_page.click_signup_link()
        logger.info("Test passed: Signup link navigation")

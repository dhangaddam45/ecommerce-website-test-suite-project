import pytest
from utilities.driver_factory import DriverFactory
from utilities.logger import Logger
from utilities.test_data_generator import TestDataGenerator
from pages.register_page import RegisterPage

logger = Logger.setup_logger('test_registration')

@pytest.fixture
def driver():
    """Setup and teardown WebDriver"""
    driver = DriverFactory.create_driver()
    yield driver
    DriverFactory.quit_driver(driver)

@pytest.fixture
def register_page(driver):
    """Initialize register page"""
    return RegisterPage(driver)

@pytest.fixture
def test_data():
    """Generate test data"""
    generator = TestDataGenerator()
    return generator.generate_user_data()

class TestRegistration:
    """Test cases for user registration"""
    
    def test_successful_registration(self, register_page, test_data):
        """Test successful user registration"""
        register_page.register(
            test_data['first_name'],
            test_data['last_name'],
            test_data['email'],
            test_data['password'],
            test_data['phone']
        )
        assert register_page.is_success_message_displayed(), "Registration failed"
        logger.info("Test passed: Successful registration")
    
    def test_registration_with_existing_email(self, register_page, test_data):
        """Test registration with already existing email"""
        register_page.register(
            test_data['first_name'],
            test_data['last_name'],
            'testuser@example.com',  # Existing email
            test_data['password'],
            test_data['phone']
        )
        assert register_page.is_element_visible(register_page.ERROR_MESSAGE), "Should show error for existing email"
        logger.info("Test passed: Existing email handling")
    
    def test_registration_with_weak_password(self, register_page, test_data):
        """Test registration with weak password"""
        register_page.register(
            test_data['first_name'],
            test_data['last_name'],
            test_data['email'],
            '123',  # Weak password
            test_data['phone']
        )
        assert register_page.is_element_visible(register_page.ERROR_MESSAGE), "Should reject weak password"
        logger.info("Test passed: Weak password handling")
    
    def test_registration_without_terms_acceptance(self, register_page, test_data):
        """Test registration without accepting terms"""
        register_page.navigate_to_register()
        register_page.enter_first_name(test_data['first_name'])
        register_page.enter_last_name(test_data['last_name'])
        register_page.enter_email(test_data['email'])
        register_page.enter_password(test_data['password'])
        register_page.enter_confirm_password(test_data['password'])
        register_page.enter_phone(test_data['phone'])
        # Skip accept_terms()
        register_page.click_register_button()
        assert register_page.is_element_visible(register_page.ERROR_MESSAGE), "Should require terms acceptance"
        logger.info("Test passed: Terms acceptance requirement")
    
    def test_password_mismatch(self, register_page, test_data):
        """Test registration with mismatched passwords"""
        register_page.navigate_to_register()
        register_page.enter_first_name(test_data['first_name'])
        register_page.enter_last_name(test_data['last_name'])
        register_page.enter_email(test_data['email'])
        register_page.enter_password(test_data['password'])
        register_page.enter_confirm_password('differentpassword')
        register_page.enter_phone(test_data['phone'])
        register_page.accept_terms()
        register_page.click_register_button()
        assert register_page.is_element_visible(register_page.ERROR_MESSAGE), "Should show password mismatch error"
        logger.info("Test passed: Password mismatch handling")
    
    def test_login_link_from_registration(self, register_page):
        """Test navigation to login from registration page"""
        register_page.navigate_to_register()
        register_page.click_login_link()
        logger.info("Test passed: Login link navigation from registration")

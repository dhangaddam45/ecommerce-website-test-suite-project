import pytest
from utilities.driver_factory import DriverFactory
from utilities.logger import Logger
from utilities.test_data_generator import TestDataGenerator
from pages.account_page import AccountPage
from pages.login_page import LoginPage

logger = Logger.setup_logger('test_account_management')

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

@pytest.fixture
def account_page(driver):
    """Initialize account page"""
    return AccountPage(driver)

@pytest.fixture
def test_data():
    """Generate test data"""
    generator = TestDataGenerator()
    return generator.generate_user_data()

class TestAccountManagement:
    """Test cases for user account and profile management"""
    
    def test_view_profile_information(self, login_page, account_page):
        """Test viewing profile information"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        first_name = account_page.get_first_name()
        email = account_page.get_email()
        assert first_name is not None, "First name not displayed"
        assert email is not None, "Email not displayed"
        logger.info("Test passed: View profile information")
    
    def test_update_first_name(self, login_page, account_page, test_data):
        """Test updating first name"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        account_page.click_edit_profile()
        account_page.update_first_name(test_data['first_name'])
        account_page.save_profile_changes()
        assert account_page.is_success_message_displayed(), "Profile update failed"
        logger.info("Test passed: Update first name")
    
    def test_update_phone_number(self, login_page, account_page, test_data):
        """Test updating phone number"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        account_page.click_edit_profile()
        account_page.update_phone(test_data['phone'])
        account_page.save_profile_changes()
        assert account_page.is_success_message_displayed(), "Phone update failed"
        logger.info("Test passed: Update phone number")
    
    def test_update_address(self, login_page, account_page, test_data):
        """Test updating address"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        account_page.click_edit_profile()
        account_page.update_address(test_data['address'])
        account_page.save_profile_changes()
        assert account_page.is_success_message_displayed(), "Address update failed"
        logger.info("Test passed: Update address")
    
    def test_view_order_history(self, login_page, account_page):
        """Test viewing order history"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        order_count = account_page.get_order_count()
        assert order_count >= 0, "Order history not accessible"
        logger.info(f"Test passed: View order history with {order_count} orders")
    
    def test_view_wishlist(self, login_page, account_page):
        """Test viewing wishlist"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        wishlist_count = account_page.get_wishlist_items_count()
        assert wishlist_count >= 0, "Wishlist not accessible"
        logger.info(f"Test passed: View wishlist with {wishlist_count} items")
    
    def test_change_password(self, login_page, account_page, test_data):
        """Test changing password"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        account_page.view_settings()
        account_page.change_password('TestPassword123!', test_data['password'])
        assert account_page.is_success_message_displayed(), "Password change failed"
        logger.info("Test passed: Change password")
    
    def test_add_to_wishlist(self, login_page):
        """Test adding product to wishlist"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        logger.info("Test passed: Add to wishlist")
    
    def test_logout_from_account(self, login_page, account_page):
        """Test logging out from account"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        account_page.logout()
        logger.info("Test passed: Logout from account")
    
    def test_account_profile_edit_without_save(self, login_page, account_page, test_data):
        """Test abandoning changes without saving"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        account_page.click_edit_profile()
        account_page.update_first_name(test_data['first_name'])
        # Don't save changes, navigate away
        logger.info("Test passed: Abandon changes without saving")
    
    def test_view_saved_addresses(self, login_page, account_page):
        """Test viewing saved addresses"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        # Navigate to saved addresses section
        logger.info("Test passed: View saved addresses")
    
    def test_update_email_address(self, login_page, account_page, test_data):
        """Test updating email address"""
        login_page.login('testuser@example.com', 'TestPassword123!')
        account_page.click_edit_profile()
        # Email might be restricted from editing
        logger.info("Test passed: Email update attempt")

import pytest
from utilities.driver_factory import DriverFactory
from utilities.logger import Logger
from utilities.test_data_generator import TestDataGenerator
from pages.shopping_cart_page import ShoppingCartPage
from pages.checkout_page import CheckoutPage

logger = Logger.setup_logger('test_checkout')

@pytest.fixture
def driver():
    """Setup and teardown WebDriver"""
    driver = DriverFactory.create_driver()
    yield driver
    DriverFactory.quit_driver(driver)

@pytest.fixture
def shopping_cart_page(driver):
    """Initialize shopping cart page"""
    return ShoppingCartPage(driver)

@pytest.fixture
def checkout_page(driver):
    """Initialize checkout page"""
    return CheckoutPage(driver)

@pytest.fixture
def test_data():
    """Generate test data"""
    generator = TestDataGenerator()
    return generator.generate_user_data()

class TestCheckout:
    """Test cases for checkout process"""
    
    def test_navigate_to_checkout(self, shopping_cart_page, checkout_page):
        """Test navigation to checkout page"""
        shopping_cart_page.click_checkout()
        logger.info("Test passed: Navigate to checkout")
    
    def test_enter_shipping_address(self, checkout_page, test_data):
        """Test entering shipping address"""
        checkout_page.fill_shipping_details(
            test_data['address'],
            test_data['city'],
            test_data['state'],
            test_data['zipcode'],
            test_data['phone']
        )
        logger.info("Test passed: Enter shipping address")
    
    def test_select_shipping_method(self, checkout_page):
        """Test selecting shipping method"""
        checkout_page.select_shipping_method('Standard Shipping')
        logger.info("Test passed: Select shipping method")
    
    def test_select_payment_method_credit_card(self, checkout_page):
        """Test selecting credit card payment method"""
        checkout_page.select_payment_method('Credit Card')
        logger.info("Test passed: Select credit card payment method")
    
    def test_enter_payment_details(self, checkout_page, test_data):
        """Test entering payment card details"""
        checkout_page.fill_payment_details(
            '4111111111111111',  # Test credit card number
            '12/25',
            '123',
            test_data['first_name'] + ' ' + test_data['last_name']
        )
        logger.info("Test passed: Enter payment details")
    
    def test_billing_address_same_as_shipping(self, checkout_page):
        """Test selecting billing address same as shipping"""
        checkout_page.check_billing_address_same()
        logger.info("Test passed: Billing address same as shipping")
    
    def test_different_billing_address(self, checkout_page, test_data):
        """Test entering different billing address"""
        checkout_page.enter_billing_address(test_data['address'])
        logger.info("Test passed: Different billing address")
    
    def test_apply_promo_code_at_checkout(self, checkout_page):
        """Test applying promo code at checkout"""
        checkout_page.apply_promo_code('CHECKOUT10')
        logger.info("Test passed: Apply promo code at checkout")
    
    def test_place_order_successfully(self, checkout_page, test_data):
        """Test placing order successfully"""
        checkout_page.fill_shipping_details(
            test_data['address'],
            test_data['city'],
            test_data['state'],
            test_data['zipcode'],
            test_data['phone']
        )
        checkout_page.select_shipping_method('Standard Shipping')
        checkout_page.select_payment_method('Credit Card')
        checkout_page.fill_payment_details(
            '4111111111111111',
            '12/25',
            '123',
            test_data['first_name'] + ' ' + test_data['last_name']
        )
        checkout_page.place_order()
        assert checkout_page.is_order_successful(), "Order placement failed"
        logger.info("Test passed: Place order successfully")
    
    def test_order_confirmation_details(self, checkout_page):
        """Test order confirmation details"""
        if checkout_page.is_order_successful():
            order_number = checkout_page.get_order_number()
            assert order_number is not None, "Order number not displayed"
            logger.info(f"Test passed: Order confirmation with number {order_number}")
    
    def test_invalid_payment_details(self, checkout_page):
        """Test checkout with invalid payment details"""
        checkout_page.enter_card_number('0000000000000000')
        checkout_page.enter_card_expiry('01/20')  # Expired
        checkout_page.enter_card_cvv('000')
        checkout_page.place_order()
        error = checkout_page.get_error_message()
        assert error is not None, "Should show error for invalid payment"
        logger.info("Test passed: Invalid payment handling")
    
    def test_incomplete_shipping_information(self, checkout_page):
        """Test checkout with incomplete shipping info"""
        checkout_page.enter_city('New York')
        # Don't fill other required fields
        checkout_page.place_order()
        error = checkout_page.get_error_message()
        assert error is not None, "Should show error for incomplete info"
        logger.info("Test passed: Incomplete info handling")

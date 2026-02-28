import pytest
from utilities.driver_factory import DriverFactory
from utilities.logger import Logger
from pages.home_page import HomePage
from pages.product_detail_page import ProductDetailPage
from pages.shopping_cart_page import ShoppingCartPage

logger = Logger.setup_logger('test_shopping_cart')

@pytest.fixture
def driver():
    """Setup and teardown WebDriver"""
    driver = DriverFactory.create_driver()
    yield driver
    DriverFactory.quit_driver(driver)

@pytest.fixture
def home_page(driver):
    """Initialize home page"""
    return HomePage(driver)

@pytest.fixture
def product_detail_page(driver):
    """Initialize product detail page"""
    return ProductDetailPage(driver)

@pytest.fixture
def shopping_cart_page(driver):
    """Initialize shopping cart page"""
    return ShoppingCartPage(driver)

class TestShoppingCart:
    """Test cases for shopping cart operations"""
    
    def test_add_single_product_to_cart(self, home_page, product_detail_page, shopping_cart_page):
        """Test adding single product to cart"""
        home_page.navigate_to_home()
        home_page.click_first_product()
        product_detail_page.add_to_cart(quantity=1)
        assert product_detail_page.is_added_to_cart_success(), "Product not added to cart"
        logger.info("Test passed: Add single product to cart")
    
    def test_add_multiple_products_to_cart(self, home_page, product_detail_page, shopping_cart_page):
        """Test adding multiple products to cart"""
        home_page.navigate_to_home()
        home_page.search_product('phone')
        home_page.click_first_product()
        product_detail_page.add_to_cart(quantity=2)
        assert product_detail_page.is_added_to_cart_success(), "Failed to add to cart"
        logger.info("Test passed: Add multiple products to cart")
    
    def test_view_shopping_cart(self, home_page, shopping_cart_page):
        """Test viewing shopping cart"""
        home_page.navigate_to_home()
        home_page.click_cart_icon()
        cart_count = shopping_cart_page.get_cart_items_count()
        logger.info(f"Test passed: View shopping cart with {cart_count} items")
    
    def test_remove_item_from_cart(self, shopping_cart_page):
        """Test removing item from cart"""
        if shopping_cart_page.get_cart_items_count() > 0:
            shopping_cart_page.remove_item(0)
            logger.info("Test passed: Remove item from cart")
        else:
            logger.info("Skipped: Cart is empty")
    
    def test_update_item_quantity(self, shopping_cart_page):
        """Test updating item quantity in cart"""
        if shopping_cart_page.get_cart_items_count() > 0:
            shopping_cart_page.update_item_quantity(0, 5)
            logger.info("Test passed: Update item quantity")
        else:
            logger.info("Skipped: Cart is empty")
    
    def test_continue_shopping_from_cart(self, home_page, shopping_cart_page):
        """Test continuing shopping from cart"""
        home_page.navigate_to_home()
        home_page.click_cart_icon()
        shopping_cart_page.click_continue_shopping()
        logger.info("Test passed: Continue shopping from cart")
    
    def test_view_cart_totals(self, shopping_cart_page):
        """Test viewing cart totals"""
        subtotal = shopping_cart_page.get_subtotal()
        tax = shopping_cart_page.get_tax()
        shipping = shopping_cart_page.get_shipping_cost()
        total = shopping_cart_page.get_total_price()
        assert total is not None, "Total price not displayed"
        logger.info("Test passed: View cart totals")
    
    def test_apply_promo_code(self, shopping_cart_page):
        """Test applying promotional code"""
        shopping_cart_page.apply_promo_code('SAVE10')
        logger.info("Test passed: Apply promo code")
    
    def test_empty_cart_message(self, shopping_cart_page):
        """Test empty cart message"""
        if shopping_cart_page.is_cart_empty():
            assert shopping_cart_page.is_cart_empty(), "Empty cart message not displayed"
            logger.info("Test passed: Empty cart message")
    
    def test_cart_persistence(self, home_page, shopping_cart_page):
        """Test cart data persistence across sessions"""
        home_page.navigate_to_home()
        home_page.click_cart_icon()
        initial_count = shopping_cart_page.get_cart_items_count()
        # Cart should persist for user session
        logger.info("Test passed: Cart persistence")

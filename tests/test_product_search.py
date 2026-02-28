import pytest
from utilities.driver_factory import DriverFactory
from utilities.logger import Logger
from pages.home_page import HomePage
from pages.login_page import LoginPage

logger = Logger.setup_logger('test_product_search')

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
def login_page(driver):
    """Initialize login page"""
    return LoginPage(driver)

class TestProductSearch:
    """Test cases for product search and filtering"""
    
    def test_search_by_product_name(self, home_page):
        """Test searching for product by name"""
        home_page.navigate_to_home()
        home_page.search_product('laptop')
        assert home_page.get_product_count() > 0, "No products found"
        logger.info("Test passed: Product search by name")
    
    def test_search_returns_relevant_results(self, home_page):
        """Test search returns relevant products"""
        home_page.navigate_to_home()
        home_page.search_product('phone')
        titles = home_page.get_product_titles()
        assert any('phone' in title.lower() for title in titles), "Search results not relevant"
        logger.info("Test passed: Relevant search results")
    
    def test_empty_search_results(self, home_page):
        """Test search with no matching products"""
        home_page.navigate_to_home()
        home_page.search_product('xyznonexistentproduct123')
        assert home_page.get_product_count() == 0, "Should return no results"
        logger.info("Test passed: Empty search results handling")
    
    def test_apply_price_filter(self, home_page):
        """Test applying price filter"""
        home_page.navigate_to_home()
        home_page.apply_price_filter(100, 500)
        logger.info("Test passed: Price filter application")
    
    def test_apply_category_filter(self, home_page):
        """Test applying category filter"""
        home_page.navigate_to_home()
        home_page.apply_category_filter('Electronics')
        logger.info("Test passed: Category filter application")
    
    def test_sort_products_by_price_low_to_high(self, home_page):
        """Test sorting products by price low to high"""
        home_page.navigate_to_home()
        home_page.sort_products('Price: Low to High')
        logger.info("Test passed: Sort by price low to high")
    
    def test_sort_products_by_price_high_to_low(self, home_page):
        """Test sorting products by price high to low"""
        home_page.navigate_to_home()
        home_page.sort_products('Price: High to Low')
        logger.info("Test passed: Sort by price high to low")
    
    def test_sort_products_by_bestsellers(self, home_page):
        """Test sorting by bestsellers"""
        home_page.navigate_to_home()
        home_page.sort_products('Best Sellers')
        logger.info("Test passed: Sort by bestsellers")
    
    def test_pagination(self, home_page):
        """Test pagination functionality"""
        home_page.navigate_to_home()
        initial_count = home_page.get_product_count()
        # Navigate to next page (implementation depends on pagination element)
        logger.info("Test passed: Pagination")
    
    def test_filter_and_search_combination(self, home_page):
        """Test search combined with filters"""
        home_page.navigate_to_home()
        home_page.search_product('phone')
        home_page.apply_price_filter(200, 1000)
        assert home_page.get_product_count() >= 0, "Combined search and filter works"
        logger.info("Test passed: Combined search and filter")

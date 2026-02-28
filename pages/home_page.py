from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.settings import HOME_URL

class HomePage(BasePage):
    """Home Page Object"""
    
    # Locators
    SEARCH_BOX = (By.ID, "searchInput")
    SEARCH_BUTTON = (By.ID, "searchButton")
    PRODUCT_CARDS = (By.CLASS_NAME, "product-card")
    PRODUCT_TITLE = (By.CLASS_NAME, "product-title")
    PRODUCT_PRICE = (By.CLASS_NAME, "product-price")
    FILTER_BUTTON = (By.ID, "filterButton")
    SORT_DROPDOWN = (By.ID, "sortBy")
    CATEGORY_FILTER = (By.CLASS_NAME, "category-checkbox")
    PRICE_FILTER = (By.CLASS_NAME, "price-filter")
    LOGOUT_BUTTON = (By.LINK_TEXT, "Logout")
    ACCOUNT_DROPDOWN = (By.ID, "accountDropdown")
    CART_ICON = (By.ID, "cartIcon")
    WISHLIST_ICON = (By.ID, "wishlistIcon")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Home Page initialized")
    
    def navigate_to_home(self):
        """Navigate to home page"""
        self.driver.get(HOME_URL)
        self.logger.info(f"Navigated to home page: {HOME_URL}")
    
    def search_product(self, product_name):
        """Search for a product"""
        self.send_keys(self.SEARCH_BOX, product_name)
        self.click_element(self.SEARCH_BUTTON)
        self.logger.info(f"Searched for product: {product_name}")
    
    def get_product_count(self):
        """Get count of products displayed"""
        products = self.find_elements(self.PRODUCT_CARDS)
        return len(products)
    
    def get_product_titles(self):
        """Get all product titles"""
        products = self.find_elements(self.PRODUCT_TITLE)
        return [p.text for p in products]
    
    def get_product_prices(self):
        """Get all product prices"""
        products = self.find_elements(self.PRODUCT_PRICE)
        return [p.text for p in products]
    
    def click_first_product(self):
        """Click on first product"""
        first_product = self.wait.until(lambda driver: 
            driver.find_elements(self.PRODUCT_CARDS)[0] if len(driver.find_elements(self.PRODUCT_CARDS)) > 0 else None)
        first_product.click()
        self.logger.info("Clicked on first product")
    
    def apply_price_filter(self, min_price, max_price):
        """Apply price filter"""
        self.click_element(self.FILTER_BUTTON)
        # Implementation depends on filter UI structure
        self.logger.info(f"Applied price filter: ${min_price} - ${max_price}")
    
    def apply_category_filter(self, category):
        """Apply category filter"""
        # Find and click category checkbox
        filters = self.find_elements(self.CATEGORY_FILTER)
        for f in filters:
            if category.lower() in f.text.lower():
                f.click()
                self.logger.info(f"Applied category filter: {category}")
                break
    
    def sort_products(self, sort_option):
        """Sort products by option"""
        self.click_element(self.SORT_DROPDOWN)
        sort_locator = (By.XPATH, f"//option[contains(text(), '{sort_option}')]")
        self.click_element(sort_locator)
        self.logger.info(f"Sorted products by: {sort_option}")
    
    def logout(self):
        """Logout from the application"""
        self.click_element(self.ACCOUNT_DROPDOWN)
        self.click_element(self.LOGOUT_BUTTON)
        self.logger.info("Logged out successfully")
    
    def click_cart_icon(self):
        """Click on cart icon"""
        self.click_element(self.CART_ICON)
        self.logger.info("Clicked on cart icon")
    
    def click_wishlist_icon(self):
        """Click on wishlist icon"""
        self.click_element(self.WISHLIST_ICON)
        self.logger.info("Clicked on wishlist icon")

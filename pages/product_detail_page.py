from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductDetailPage(BasePage):
    """Product Detail Page Object"""
    
    # Locators
    PRODUCT_TITLE = (By.XPATH, "//h1[@class='product-title']")
    PRODUCT_PRICE = (By.XPATH, "//span[@class='product-price']")
    PRODUCT_DESCRIPTION = (By.XPATH, "//div[@class='product-description']")
    PRODUCT_RATING = (By.XPATH, "//div[@class='product-rating']")
    QUANTITY_INPUT = (By.ID, "quantity")
    ADD_TO_CART_BUTTON = (By.XPATH, "//button[contains(text(), 'Add to Cart')]")
    ADD_TO_WISHLIST_BUTTON = (By.XPATH, "//button[contains(text(), 'Add to Wishlist')]")
    SUCCESS_MESSAGE = (By.XPATH, "//div[@class='success-message']")
    REVIEWS_SECTION = (By.ID, "reviews")
    RELATED_PRODUCTS = (By.CLASS_NAME, "related-product")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Product Detail Page initialized")
    
    def get_product_title(self):
        """Get product title"""
        return self.get_text(self.PRODUCT_TITLE)
    
    def get_product_price(self):
        """Get product price"""
        return self.get_text(self.PRODUCT_PRICE)
    
    def get_product_description(self):
        """Get product description"""
        return self.get_text(self.PRODUCT_DESCRIPTION)
    
    def get_product_rating(self):
        """Get product rating"""
        rating_text = self.get_text(self.PRODUCT_RATING)
        return rating_text
    
    def set_quantity(self, quantity):
        """Set product quantity"""
        self.send_keys(self.QUANTITY_INPUT, str(quantity))
        self.logger.info(f"Set quantity to: {quantity}")
    
    def click_add_to_cart(self):
        """Click add to cart button"""
        self.click_element(self.ADD_TO_CART_BUTTON)
        self.logger.info("Clicked add to cart button")
    
    def add_to_cart(self, quantity=1):
        """Add product to cart with specified quantity"""
        self.set_quantity(quantity)
        self.click_add_to_cart()
        self.logger.info(f"Added {quantity} item(s) to cart")
    
    def is_added_to_cart_success(self):
        """Check if product was successfully added to cart"""
        return self.is_element_visible(self.SUCCESS_MESSAGE)
    
    def click_add_to_wishlist(self):
        """Click add to wishlist button"""
        self.click_element(self.ADD_TO_WISHLIST_BUTTON)
        self.logger.info("Clicked add to wishlist button")
    
    def get_related_products_count(self):
        """Get count of related products"""
        products = self.find_elements(self.RELATED_PRODUCTS)
        return len(products)
    
    def scroll_to_reviews(self):
        """Scroll to reviews section"""
        self.scroll_to_element(self.REVIEWS_SECTION)
        self.logger.info("Scrolled to reviews section")

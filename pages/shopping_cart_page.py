from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ShoppingCartPage(BasePage):
    """Shopping Cart Page Object"""
    
    # Locators
    CART_ITEMS = (By.CLASS_NAME, "cart-item")
    ITEM_NAME = (By.CLASS_NAME, "item-name")
    ITEM_PRICE = (By.CLASS_NAME, "item-price")
    ITEM_QUANTITY = (By.CLASS_NAME, "item-quantity")
    ITEM_TOTAL = (By.CLASS_NAME, "item-total")
    REMOVE_BUTTON = (By.CLASS_NAME, "remove-button")
    UPDATE_QUANTITY_BUTTON = (By.CLASS_NAME, "update-quantity")
    SUBTOTAL = (By.ID, "subtotal")
    TAX = (By.ID, "tax")
    SHIPPING = (By.ID, "shipping")
    TOTAL_PRICE = (By.ID, "totalPrice")
    CHECKOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Checkout')]")
    CONTINUE_SHOPPING = (By.XPATH, "//button[contains(text(), 'Continue Shopping')]")
    EMPTY_CART_MESSAGE = (By.XPATH, "//div[contains(text(), 'Your cart is empty')]")
    PROMO_CODE_INPUT = (By.ID, "promoCode")
    APPLY_PROMO = (By.XPATH, "//button[contains(text(), 'Apply')]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Shopping Cart Page initialized")
    
    def get_cart_items_count(self):
        """Get number of items in cart"""
        items = self.find_elements(self.CART_ITEMS)
        return len(items)
    
    def is_cart_empty(self):
        """Check if cart is empty"""
        return self.is_element_visible(self.EMPTY_CART_MESSAGE)
    
    def get_item_names(self):
        """Get all item names in cart"""
        items = self.find_elements(self.ITEM_NAME)
        return [item.text for item in items]
    
    def get_item_prices(self):
        """Get all item prices"""
        items = self.find_elements(self.ITEM_PRICE)
        return [item.text for item in items]
    
    def get_subtotal(self):
        """Get subtotal"""
        return self.get_text(self.SUBTOTAL)
    
    def get_tax(self):
        """Get tax amount"""
        return self.get_text(self.TAX)
    
    def get_shipping_cost(self):
        """Get shipping cost"""
        return self.get_text(self.SHIPPING)
    
    def get_total_price(self):
        """Get total price"""
        return self.get_text(self.TOTAL_PRICE)
    
    def update_item_quantity(self, item_index, new_quantity):
        """Update quantity of specific item"""
        items = self.find_elements(self.ITEM_QUANTITY)
        items[item_index].clear()
        items[item_index].send_keys(str(new_quantity))
        
        update_buttons = self.find_elements(self.UPDATE_QUANTITY_BUTTON)
        update_buttons[item_index].click()
        self.logger.info(f"Updated item {item_index} quantity to {new_quantity}")
    
    def remove_item(self, item_index):
        """Remove item from cart"""
        remove_buttons = self.find_elements(self.REMOVE_BUTTON)
        remove_buttons[item_index].click()
        self.logger.info(f"Removed item {item_index} from cart")
    
    def apply_promo_code(self, promo_code):
        """Apply promotional code"""
        self.send_keys(self.PROMO_CODE_INPUT, promo_code)
        self.click_element(self.APPLY_PROMO)
        self.logger.info(f"Applied promo code: {promo_code}")
    
    def click_checkout(self):
        """Click checkout button"""
        self.click_element(self.CHECKOUT_BUTTON)
        self.logger.info("Clicked checkout button")
    
    def click_continue_shopping(self):
        """Click continue shopping button"""
        self.click_element(self.CONTINUE_SHOPPING)
        self.logger.info("Clicked continue shopping button")

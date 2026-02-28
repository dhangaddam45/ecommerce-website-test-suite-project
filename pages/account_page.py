from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AccountPage(BasePage):
    """Account/Profile Management Page Object"""
    
    # Locators
    PROFILE_SECTION = (By.ID, "profileSection")
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "email")
    PHONE = (By.ID, "phone")
    ADDRESS = (By.ID, "address")
    CITY = (By.ID, "city")
    STATE = (By.ID, "state")
    ZIP_CODE = (By.ID, "zipCode")
    EDIT_PROFILE_BUTTON = (By.XPATH, "//button[contains(text(), 'Edit Profile')]")
    SAVE_CHANGES_BUTTON = (By.XPATH, "//button[contains(text(), 'Save Changes')]")
    ORDER_HISTORY_TAB = (By.XPATH, "//a[contains(text(), 'Order History')]")
    WISHLIST_TAB = (By.XPATH, "//a[contains(text(), 'Wishlist')]")
    SETTINGS_TAB = (By.XPATH, "//a[contains(text(), 'Settings')]")
    ORDER_ITEMS = (By.CLASS_NAME, "order-item")
    WISHLIST_ITEMS = (By.CLASS_NAME, "wishlist-item")
    CHANGE_PASSWORD_BUTTON = (By.XPATH, "//button[contains(text(), 'Change Password')]")
    OLD_PASSWORD = (By.ID, "oldPassword")
    NEW_PASSWORD = (By.ID, "newPassword")
    CONFIRM_PASSWORD = (By.ID, "confirmPassword")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Logout')]")
    SUCCESS_MESSAGE = (By.XPATH, "//div[@class='success-message']")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.logger.info("Account Page initialized")
    
    def get_first_name(self):
        """Get first name from profile"""
        return self.get_text(self.FIRST_NAME)
    
    def get_last_name(self):
        """Get last name from profile"""
        return self.get_text(self.LAST_NAME)
    
    def get_email(self):
        """Get email from profile"""
        return self.get_text(self.EMAIL)
    
    def get_phone(self):
        """Get phone from profile"""
        return self.get_text(self.PHONE)
    
    def click_edit_profile(self):
        """Click edit profile button"""
        self.click_element(self.EDIT_PROFILE_BUTTON)
        self.logger.info("Clicked edit profile button")
    
    def update_first_name(self, first_name):
        """Update first name"""
        self.send_keys(self.FIRST_NAME, first_name)
        self.logger.info(f"Updated first name to: {first_name}")
    
    def update_last_name(self, last_name):
        """Update last name"""
        self.send_keys(self.LAST_NAME, last_name)
        self.logger.info(f"Updated last name to: {last_name}")
    
    def update_phone(self, phone):
        """Update phone number"""
        self.send_keys(self.PHONE, phone)
        self.logger.info(f"Updated phone to: {phone}")
    
    def update_address(self, address):
        """Update address"""
        self.send_keys(self.ADDRESS, address)
        self.logger.info(f"Updated address to: {address}")
    
    def save_profile_changes(self):
        """Save profile changes"""
        self.click_element(self.SAVE_CHANGES_BUTTON)
        self.logger.info("Saved profile changes")
    
    def view_order_history(self):
        """Click on order history tab"""
        self.click_element(self.ORDER_HISTORY_TAB)
        self.logger.info("Clicked on order history tab")
    
    def get_order_count(self):
        """Get number of orders in history"""
        self.view_order_history()
        orders = self.find_elements(self.ORDER_ITEMS)
        return len(orders)
    
    def view_wishlist(self):
        """Click on wishlist tab"""
        self.click_element(self.WISHLIST_TAB)
        self.logger.info("Clicked on wishlist tab")
    
    def get_wishlist_items_count(self):
        """Get number of items in wishlist"""
        self.view_wishlist()
        items = self.find_elements(self.WISHLIST_ITEMS)
        return len(items)
    
    def view_settings(self):
        """Click on settings tab"""
        self.click_element(self.SETTINGS_TAB)
        self.logger.info("Clicked on settings tab")
    
    def click_change_password(self):
        """Click change password button"""
        self.click_element(self.CHANGE_PASSWORD_BUTTON)
        self.logger.info("Clicked change password button")
    
    def change_password(self, old_password, new_password):
        """Change account password"""
        self.click_change_password()
        self.send_keys(self.OLD_PASSWORD, old_password)
        self.send_keys(self.NEW_PASSWORD, new_password)
        self.send_keys(self.CONFIRM_PASSWORD, new_password)
        save_button = (By.XPATH, "//button[contains(text(), 'Update Password')]")
        self.click_element(save_button)
        self.logger.info("Password changed")
    
    def logout(self):
        """Logout from account"""
        self.click_element(self.LOGOUT_BUTTON)
        self.logger.info("Logged out from account")
    
    def is_success_message_displayed(self):
        """Check if success message is displayed"""
        return self.is_element_visible(self.SUCCESS_MESSAGE)

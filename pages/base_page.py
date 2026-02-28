import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from config.settings import EXPLICIT_WAIT, SCREENSHOT_DIR
import os
from datetime import datetime

class BasePage:
    """Base Page class with common methods for all page objects"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)
        self.actions = ActionChains(driver)
        self.logger = logging.getLogger(self.__class__.__name__)
    
    def find_element(self, locator):
        """Find element with explicit wait"""
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            self.logger.info(f"Element found: {locator}")
            return element
        except Exception as e:
            self.logger.error(f"Element not found: {locator}. Error: {str(e)}")
            self.take_screenshot(f"element_not_found_{locator}")
            raise
    
    def find_elements(self, locator):
        """Find multiple elements"""
        return self.driver.find_elements(*locator)
    
    def click_element(self, locator):
        """Click an element with explicit wait"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        self.logger.info(f"Clicked element: {locator}")
    
    def send_keys(self, locator, keys):
        """Send keys to an element"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(keys)
        self.logger.info(f"Sent keys to element: {locator}")
    
    def get_text(self, locator):
        """Get text from an element"""
        element = self.find_element(locator)
        return element.text
    
    def is_element_present(self, locator):
        """Check if element is present"""
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            return True
        except:
            return False
    
    def is_element_visible(self, locator):
        """Check if element is visible"""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False
    
    def wait_for_element_to_disappear(self, locator):
        """Wait for element to disappear"""
        self.wait.until(EC.invisibility_of_element_located(locator))
        self.logger.info(f"Element disappeared: {locator}")
    
    def hover_over_element(self, locator):
        """Hover over an element"""
        element = self.find_element(locator)
        self.actions.move_to_element(element).perform()
        self.logger.info(f"Hovered over element: {locator}")
    
    def scroll_to_element(self, locator):
        """Scroll to an element"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        self.logger.info(f"Scrolled to element: {locator}")
    
    def get_current_url(self):
        """Get current page URL"""
        return self.driver.current_url
    
    def wait_for_url(self, url):
        """Wait for specific URL"""
        self.wait.until(EC.url_contains(url))
        self.logger.info(f"URL contains: {url}")
    
    def take_screenshot(self, filename):
        """Take screenshot and save it"""
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(SCREENSHOT_DIR, f"{filename}_{timestamp}.png")
        self.driver.save_screenshot(filepath)
        self.logger.info(f"Screenshot saved: {filepath}")
    
    def switch_to_frame(self, locator):
        """Switch to iframe"""
        frame = self.find_element(locator)
        self.driver.switch_to.frame(frame)
        self.logger.info(f"Switched to frame: {locator}")
    
    def switch_out_of_frame(self):
        """Switch out of iframe"""
        self.driver.switch_to.default_content()
        self.logger.info("Switched out of frame")

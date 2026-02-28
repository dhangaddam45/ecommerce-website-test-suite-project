from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from config.settings import BROWSER, HEADLESS, IMPLICIT_WAIT

class DriverFactory:
    """Driver factory for creating WebDriver instances"""
    
    @staticmethod
    def create_driver(browser=BROWSER):
        """Create and return WebDriver instance"""
        
        if browser.lower() == 'chrome':
            options = webdriver.ChromeOptions()
            if HEADLESS:
                options.add_argument('--headless')
            
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
        
        elif browser.lower() == 'firefox':
            options = webdriver.FirefoxOptions()
            if HEADLESS:
                options.add_argument('--headless')
            
            service = FirefoxService(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service, options=options)
        
        else:
            raise ValueError(f"Unsupported browser: {browser}")
        
        driver.implicitly_wait(IMPLICIT_WAIT)
        return driver
    
    @staticmethod
    def quit_driver(driver):
        """Close and quit WebDriver"""
        if driver:
            driver.quit()

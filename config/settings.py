import os
from dotenv import load_dotenv

load_dotenv()

# Browser Configuration
BROWSER = os.getenv('BROWSER', 'chrome')
HEADLESS = os.getenv('HEADLESS', 'False').lower() == 'true'
IMPLICIT_WAIT = int(os.getenv('IMPLICIT_WAIT', 10))
EXPLICIT_WAIT = int(os.getenv('EXPLICIT_WAIT', 15))

# Application URLs
BASE_URL = os.getenv('BASE_URL', 'https://demo.ecommerce.com')
LOGIN_URL = f'{BASE_URL}/login'
REGISTER_URL = f'{BASE_URL}/register'
HOME_URL = BASE_URL

# Test Data
TEST_USERNAME = os.getenv('TEST_USERNAME', 'testuser@example.com')
TEST_PASSWORD = os.getenv('TEST_PASSWORD', 'TestPassword123!')
TEST_FIRST_NAME = 'John'
TEST_LAST_NAME = 'Doe'
TEST_EMAIL = 'johndoe@example.com'
TEST_PHONE = '1234567890'
TEST_ADDRESS = '123 Main Street'
TEST_CITY = 'New York'
TEST_STATE = 'NY'
TEST_ZIP = '10001'

# Logging Configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_DIR = 'logs'

# Report Configuration
REPORT_DIR = 'reports'
SCREENSHOT_DIR = os.path.join(REPORT_DIR, 'screenshots')

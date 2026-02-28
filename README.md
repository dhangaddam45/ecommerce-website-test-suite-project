# E-Commerce Website Test Automation Suite

## Project Overview
A comprehensive Selenium-based automation testing framework for e-commerce websites. This suite provides test coverage for all major e-commerce functionalities including user registration, authentication, product search, shopping cart, checkout, and account management.

## Features
- **User Registration & Authentication**: Login/logout, password reset, social media login
- **Product Search & Filtering**: Search functionality, filters, sorting, pagination
- **Shopping Cart Operations**: Add/remove items, quantity updates, cart persistence
- **Checkout Processes**: Payment gateway integration, address management, order confirmation
- **User Account Management**: Profile updates, order history, wishlist functionality

## Project Structure
```
Ecommerce Website Test Suite Project/
├── pages/                      # Page Object Model
│   ├── base_page.py           # Base page class with common methods
│   ├── login_page.py          # Login page objects
│   ├── register_page.py       # Registration page objects
│   ├── home_page.py           # Home/dashboard page objects
│   ├── product_detail_page.py # Product detail page objects
│   ├── shopping_cart_page.py  # Shopping cart page objects
│   ├── checkout_page.py       # Checkout page objects
│   └── account_page.py        # Account management page objects
├── tests/                      # Test cases
│   ├── test_login.py          # Login functionality tests
│   ├── test_registration.py   # Registration tests
│   ├── test_product_search.py # Product search & filtering tests
│   ├── test_shopping_cart.py  # Shopping cart tests
│   ├── test_checkout.py       # Checkout process tests
│   └── test_account_management.py # Account management tests
├── utilities/                  # Utility modules
│   ├── driver_factory.py      # WebDriver factory
│   ├── logger.py              # Logging configuration
│   └── test_data_generator.py # Test data generation
├── config/                     # Configuration files
│   └── settings.py            # Application settings
├── data/                       # Test data
│   └── test_data.yaml         # Test data in YAML format
├── reports/                    # Test reports and screenshots
├── requirements.txt            # Python dependencies
├── pytest.ini                  # Pytest configuration
├── setup.cfg                   # Setup configuration
├── .env.example               # Environment variables template
└── README.md                   # This file
```

## Requirements
- Python 3.8+
- Selenium 4.15.2
- Pytest 7.4.3
- Chrome/Firefox browser

## Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd "Ecommerce Website Test Suite Project"
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
```bash
cp .env.example .env
# Edit .env file with your configuration
```

## Configuration

### Environment Variables (.env)
```
BROWSER=chrome
HEADLESS=False
IMPLICIT_WAIT=10
EXPLICIT_WAIT=15
BASE_URL=https://demo.ecommerce.com
TEST_USERNAME=testuser@example.com
TEST_PASSWORD=TestPassword123!
LOG_LEVEL=INFO
```

### Supported Browsers
- Chrome (default)
- Firefox

## Running Tests

### Run All Tests
```bash
pytest
```

### Run Specific Test File
```bash
pytest tests/test_login.py
```

### Run Specific Test Class
```bash
pytest tests/test_login.py::TestLogin
```

### Run Specific Test Method
```bash
pytest tests/test_login.py::TestLogin::test_successful_login
```

### Run with Verbose Output
```bash
pytest -v
```

### Run with Coverage Report
```bash
pytest --cov=. --cov-report=html
```

### Run in Headless Mode
```bash
pytest --headless
```

## Test Categories

### 1. Authentication Tests (`test_login.py`)
- Successful login with valid credentials
- Login with invalid email
- Login with invalid password
- Empty credentials handling
- Remember me functionality
- Password reset flow
- Signup navigation

### 2. Registration Tests (`test_registration.py`)
- Successful user registration
- Duplicate email handling
- Weak password validation
- Terms acceptance requirement
- Password mismatch detection
- Form validation

### 3. Product Search Tests (`test_product_search.py`)
- Search by product name
- Relevant search results
- Empty search handling
- Price filtering
- Category filtering
- Product sorting
- Pagination
- Combined search and filters

### 4. Shopping Cart Tests (`test_shopping_cart.py`)
- Add single product to cart
- Add multiple products
- View shopping cart
- Remove items from cart
- Update item quantity
- Continue shopping
- Cart totals calculation
- Promotional code application
- Cart persistence

### 5. Checkout Tests (`test_checkout.py`)
- Shipping address entry
- Shipping method selection
- Payment method selection
- Card details entry
- Billing address handling
- Order placement
- Order confirmation
- Invalid payment handling
- Incomplete information handling

### 6. Account Management Tests (`test_account_management.py`)
- View profile information
- Update profile details
- Change password
- View order history
- View wishlist
- Add to wishlist
- Logout functionality
- Saved addresses

## Test Reports

### HTML Report
Test reports are generated in `reports/` directory:
```
reports/
├── report.html           # Main test report
├── screenshots/          # Screenshots from failed tests
└── coverage/            # Code coverage report
```

### View Report
```bash
# Open report in browser
start reports/report.html  # Windows
open reports/report.html   # Mac
```

## Logging

Logs are saved in the `logs/` directory with separate files for each test module:
```
logs/
├── test_login.log
├── test_registration.log
├── test_product_search.log
├── test_shopping_cart.log
├── test_checkout.log
└── test_account_management.log
```

## Page Object Model

The project uses the Page Object Model (POM) pattern for maintainability:

### Base Page Class
```python
# Provides common methods for all pages
- find_element()
- click_element()
- send_keys()
- wait_for_element()
- take_screenshot()
```

### Page Classes
Each page has specific locators and methods:
```python
class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    
    def login(self, username, password):
        # Implementation
```

## Best Practices

1. **Locators**: Use stable, unique locators (IDs > CSS > XPath)
2. **Wait Strategies**: Use explicit waits instead of implicit waits
3. **Screenshots**: Automatically captured on test failures
4. **Logging**: All actions are logged for debugging
5. **Data Generation**: Use Faker library for dynamic test data
6. **Fixtures**: Pytest fixtures for setup/teardown

## Continuous Integration

### Example GitHub Actions Workflow
```yaml
name: E2E Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - run: pip install -r requirements.txt
      - run: pytest
```

## Troubleshooting

### Common Issues

**1. WebDriver not found**
- Solution: Install webdriver-manager (included in requirements.txt)

**2. Element not found**
- Check locators are correct
- Verify wait times are sufficient
- Check for dynamic content

**3. Test timeouts**
- Increase EXPLICIT_WAIT in .env
- Check network connectivity
- Verify target website is accessible

**4. Flaky tests**
- Use explicit waits instead of sleep()
- Verify test data setup
- Check for timing issues

## Contributing

1. Create feature branch: `git checkout -b feature/feature-name`
2. Commit changes: `git commit -am 'Add feature'`
3. Push to branch: `git push origin feature/feature-name`
4. Create Pull Request

## License
MIT License - See LICENSE file

## Support
For issues, questions, or contributions, please open an issue or contact the development team.

## Version History
- v1.0.0 - Initial release with core e-commerce test suite

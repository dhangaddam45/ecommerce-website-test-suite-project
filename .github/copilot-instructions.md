# GitHub Copilot Configuration

## Project: E-Commerce Website Test Automation Suite

### Overview
Comprehensive Selenium-based automation testing framework for e-commerce platforms.

### Technology Stack
- Python 3.8+
- Selenium 4.15.2
- Pytest 7.4.3
- Page Object Model (POM) pattern
- Chrome/Firefox browsers

### Key Directories
- `pages/` - Page Object Model implementations
- `tests/` - Test case files
- `utilities/` - Helper utilities and drivers
- `config/` - Configuration settings
- `data/` - Test data files
- `reports/` - Test execution reports

### Important Files
- `requirements.txt` - Python dependencies
- `README.md` - Project documentation
- `pytest.ini` - Pytest configuration
- `.env` - Environment configuration

### Development Guidelines
1. Follow Page Object Model pattern for UI automation
2. Use explicit waits for element detection
3. Implement comprehensive logging
4. Generate test data dynamically using Faker
5. Include proper error handling and screenshots
6. Document test cases with clear docstrings
7. Use pytest fixtures for setup/teardown

### Running Tests
```bash
pip install -r requirements.txt
pytest                              # Run all tests
pytest tests/test_login.py         # Run specific file
pytest -v --html=reports/report.html  # Generate HTML report
```

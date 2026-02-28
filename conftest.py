import pytest
import os
from utilities.driver_factory import DriverFactory
from utilities.logger import Logger

logger = Logger.setup_logger('conftest')

@pytest.fixture(scope="session")
def browser_type(request):
    """Get browser type from command line or default"""
    browser = request.config.getoption("--browser")
    return browser if browser else "chrome"

@pytest.fixture(autouse=True)
def log_test_info(request):
    """Log test information"""
    logger.info(f"Starting test: {request.node.name}")
    yield
    logger.info(f"Completed test: {request.node.name}")

@pytest.fixture
def delay_between_tests():
    """Add delay between tests if needed"""
    yield
    # Can add time.sleep() here if needed

def pytest_addoption(parser):
    """Add custom command line options"""
    parser.addoption(
        "--browser", action="store", default="chrome",
        help="Browser to use: chrome or firefox"
    )
    parser.addoption(
        "--headless", action="store_true", default=False,
        help="Run tests in headless mode"
    )

def pytest_configure(config):
    """Configure pytest"""
    os.makedirs("reports", exist_ok=True)
    os.makedirs("logs", exist_ok=True)
    os.makedirs("reports/screenshots", exist_ok=True)

import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from dotenv import load_dotenv

def pytest_addoption(parser):
    """CLI options with env fallbacks; safe against double registration."""
    for opt, default in (
        ("--browser", os.getenv("BROWSER", "chrome")),
        ("--headless", os.getenv("HEADLESS", "true")),
    ):
        try:
            parser.addoption(opt, action="store", default=default)
        except ValueError:
            pass

@pytest.fixture(scope="session")
def env():
    """Load test configuration from .env (never hardcode secrets in code)."""
    load_dotenv(override=False)

    return {
        "base_url": os.getenv("BASE_URL", "https://www.hudl.com"),
        "valid_email": os.getenv("VALID_EMAIL") or os.getenv("HUDL_EMAIL"),
        "valid_password": os.getenv("VALID_PASSWORD") or os.getenv("HUDL_PASSWORD"),
    }

@pytest.fixture
def driver(request):
    """Create a fresh browser per test; headless is configurable via CLI/ENV."""
    browser = str(request.config.getoption("--browser")).lower()
    headless = str(request.config.getoption("--headless")).lower() in ("1", "true", "yes")

    if browser == "firefox":
        options = FirefoxOptions()
        options.page_load_strategy = "eager"
        if headless:
            options.add_argument("-headless")
        options.set_preference("intl.accept_languages", "en-US,en")
        drv = webdriver.Firefox(options=options)
    else:
        options = ChromeOptions()
        options.page_load_strategy = "eager"
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--lang=en-US")
        drv = webdriver.Chrome(options=options)

    drv.implicitly_wait(0)
    yield drv
    drv.quit()
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

from .base_page import BasePage


class LoginPage(BasePage):
    EMAIL = [
        (By.CSS_SELECTOR, "#username"),
        (By.CSS_SELECTOR, "input[type='email']"),
    ]
    PASSWORD = [
        (By.CSS_SELECTOR, "#password"),
    ]
    NAV_LOG_IN = [
        (By.CSS_SELECTOR, "[data-qa-id='login-select']"),
    ]
    LOGIN_WITH_HUDL = [
        (By.CSS_SELECTOR, "[data-qa-id='login-hudl']"),
    ]
    BTN_CONTINUE = [
        (By.XPATH, "//button[@type='submit' and normalize-space(.)='Continue']"),
    ]
    ERROR_LOCATORS = [
        (By.CSS_SELECTOR, "#error-cs-email-invalid"),
        (By.CSS_SELECTOR, "#error-cs-password-required"),
        (By.CSS_SELECTOR, "#error-element-password"),
    ]

    # --- Navigation ---
    def open_login_flow(self, base_url: str) -> None:
        """Go to marketing site, open login dropdown, choose 'Hudl' and wait for email field."""
        self.open(base_url)
        try:
            self.click_first(self.NAV_LOG_IN)
        except Exception:
            pass
        try:
            self.click_first(self.LOGIN_WITH_HUDL)
        except Exception:
            pass
        self.visible(self.EMAIL)

    # --- Typing ---
    def enter_email(self, value: str) -> None:
        """Type email."""
        el = self.visible(self.EMAIL)
        el.clear()
        el.send_keys(value)

    def enter_valid_email(self, value: str | None = None) -> None:
        """Type configured valid email."""
        email = value or os.getenv("VALID_EMAIL")
        if not email:
            raise AssertionError("No valid email configured. Set VALID_EMAIL in .env.")
        el = self.find_first(self.EMAIL)
        el.clear()
        el.send_keys(email)

    def enter_password(self, value: str) -> None:
        """Type password."""
        el = self.find_first(self.PASSWORD)
        el.clear()
        el.send_keys(value)

    def enter_valid_password(self, value: str | None = None) -> None:
        """Type configured valid password."""
        password = value or os.getenv("VALID_PASSWORD")
        if not password:
            raise AssertionError("No valid password configured. Set VALID_PASSWORD in .env.")
        el = self.find_first(self.PASSWORD)
        el.clear()
        el.send_keys(password)

    # --- Actions ---
    def click_continue(self, required: bool = True) -> bool:
        """Click continue button."""
        try:
            self.click_first(self.BTN_CONTINUE)
            return True
        except Exception:
            if required:
                raise
            return False

    # --- Errors ---
    def get_error_text(self, timeout: int = 10) -> str:
        """Return visible error message text, or fail after timeout."""
        for by, sel in self.ERROR_LOCATORS:
            try:
                el = WebDriverWait(self.driver, timeout).until(
                    EC.visibility_of_element_located((by, sel))
                )
                txt = (el.text or "").strip()
                if txt:
                    return txt
            except Exception:
                pass
        raise AssertionError(f"No login error became visible within {timeout}s.")
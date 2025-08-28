from urllib.parse import urlparse
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage


class HomePage(BasePage):
    BTN_UPLOAD = [ 
        (By.XPATH, "//a[normalize-space()='Upload'] | //button[normalize-space()='Upload']"), 
    ]
    USER_MENU = [
        (By.CSS_SELECTOR, "[class='uni-avatar uni-avatar--small']"),
    ]

    def _host_path(self) -> tuple[str, str]:
        """Return (host, path) in lowercase; tolerate invalid URLs."""
        try:
            u = urlparse(self.driver.current_url)
            return (u.netloc or "").lower(), (u.path or "/")
        except Exception:
            return "", ""

    def _any_visible(self, groups, short_timeout: int = 2) -> bool:
        """Return True if any locator in any group becomes visible within short timeout."""
        wait = WebDriverWait(self.driver, short_timeout)
        for group in groups:
            for loc in group:
                try:
                    wait.until(EC.visibility_of_element_located(loc))
                    return True
                except Exception:
                    continue
        return False

    def is_logged_in(self, timeout: int = 20) -> bool:
        """Consider 'logged in' if authenticated header controls appear"""
        end = time.time() + timeout
        while time.time() < end:
            if self._any_visible([self.BTN_UPLOAD, self.USER_MENU], short_timeout=1):
                return True
            time.sleep(0.2)
        return False
from typing import Iterable, Tuple, Sequence, Union
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
)

Locator = Tuple[str, str]
Locators = Union[Locator, Sequence[Locator]]

class BasePage:
    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # ----- utils -----
    def _as_list(self, locators: Locators) -> Sequence[Locator]:
        """Accept either a single (By, value) or a sequence of them."""
        if isinstance(locators, tuple) and len(locators) == 2:
            return [locators] 
        return locators  

    # ----- navigation -----
    def open(self, url: str):
        """Open a page by URL."""
        self.driver.get(url)

    # ----- finding / waiting -----
    def find_first(self, locators: Locators) -> WebElement:
        """Find the first element that matches any of the provided locators."""
        last_err = None
        for locator in self._as_list(locators):
            try:
                return self.wait.until(EC.presence_of_element_located(locator))
            except Exception as e:
                last_err = e
        if last_err:
            raise last_err
        raise AssertionError("No element found with given locators")

    def wait_clickable(self, locators: Locators) -> WebElement:
        """Wait until an element becomes clickable."""
        last_err = None
        for locator in self._as_list(locators):
            try:
                return self.wait.until(EC.element_to_be_clickable(locator))
            except Exception as e:
                last_err = e
        if last_err:
            raise last_err
        raise AssertionError("Element did not become clickable")

    def visible(self, locators: Locators) -> WebElement:
        """Wait until an element is visible on the page."""
        el = self.find_first(locators)
        return self.wait.until(EC.visibility_of(el))

    # ----- actions -----
    def click_first(self, locators: Locators) -> WebElement:
        """Click the first element that is clickable."""
        el = self.wait_clickable(locators)
        try:
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", el
            )
            el.click()
            return el
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", el)
            return el
        except StaleElementReferenceException:
            el = self.wait_clickable(locators)
            try:
                el.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", el)
            return el
        except Exception:
            self.driver.execute_script("arguments[0].click();", el)
            return el
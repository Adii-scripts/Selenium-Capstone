"""
pages/base_page.py
~~~~~~~~~~~~~~~~~~
Base page class – all page objects inherit from here.
Wraps WebDriverWait-based helpers so individual page classes stay concise.
"""

import logging
from typing import Tuple

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT = 15  # seconds


class BasePage:
    """Shared driver helpers used by every page object."""

    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.driver = driver
        self.timeout = timeout
        self._wait = WebDriverWait(driver, timeout)

    # ── Navigation ───────────────────────────────────────────────────────────

    def open(self, url: str) -> None:
        """Navigate to *url*."""
        logger.info("Navigating to %s", url)
        self.driver.get(url)

    def get_title(self) -> str:
        """Return the current page title."""
        return self.driver.title

    def get_current_url(self) -> str:
        """Return the current URL."""
        return self.driver.current_url

    # ── Element helpers ──────────────────────────────────────────────────────

    def find(self, locator: Tuple[str, str]) -> WebElement:
        """Wait for *locator* to be present in the DOM and return the element."""
        return self._wait.until(
            EC.presence_of_element_located(locator),
            message=f"Element not found in DOM: {locator}",
        )

    def find_clickable(self, locator: Tuple[str, str]) -> WebElement:
        """Wait for *locator* to be clickable and return it."""
        return self._wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Element not clickable: {locator}",
        )

    def find_visible(self, locator: Tuple[str, str]) -> WebElement:
        """Wait for *locator* to be visible and return it."""
        return self._wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Element not visible: {locator}",
        )

    def click(self, locator: Tuple[str, str]) -> None:
        """Wait for *locator* to be clickable then click it."""
        element = self.find_clickable(locator)
        logger.debug("Clicking element: %s", locator)
        element.click()

    def type_text(self, locator: Tuple[str, str], text: str) -> None:
        """Clear the field at *locator* and type *text*."""
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)
        logger.debug("Typed '%s' into %s", text, locator)

    def get_attribute(self, locator: Tuple[str, str], attribute: str) -> str:
        """Return the value of *attribute* on the element at *locator*."""
        return self.find(locator).get_attribute(attribute) or ""

    def is_displayed(self, locator: Tuple[str, str], timeout: int = 5) -> bool:
        """
        Return True if the element is visible within *timeout* seconds,
        False if it is not found or not visible.
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_text(self, locator: Tuple[str, str]) -> str:
        """Return the visible text of the element at *locator*."""
        return self.find_visible(locator).text.strip()

    # ── Alert helpers ────────────────────────────────────────────────────────

    def dismiss_alert_if_present(self, timeout: int = 3) -> bool:
        """
        Dismiss an alert if one appears within *timeout* seconds.
        Returns True if an alert was dismissed, False otherwise.
        """
        try:
            alert = WebDriverWait(self.driver, timeout).until(EC.alert_is_present())
            text = alert.text
            alert.accept()
            logger.info("Alert dismissed: %s", text)
            return True
        except TimeoutException:
            return False

    # ── Wait helpers ─────────────────────────────────────────────────────────

    def wait_for_url_to_contain(self, fragment: str) -> bool:
        """Wait until the current URL contains *fragment*."""
        try:
            return self._wait.until(EC.url_contains(fragment))
        except TimeoutException:
            return False

    def wait_for_title_to_contain(self, fragment: str) -> bool:
        """Wait until the page title contains *fragment*."""
        try:
            return self._wait.until(EC.title_contains(fragment))
        except TimeoutException:
            return False

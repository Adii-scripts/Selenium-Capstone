"""
pages/home_page.py
~~~~~~~~~~~~~~~~~~
Page Object for the Guru99 Bank Manager home page shown after a successful login.

Locators verified against the live-site post-login page structure:
  - "Manager" text in the top navigation / welcome area: partial link text
  - "New Customer" link in the left-hand navigation menu
  - A unique element confirming we are on the home page (the "Manager Id:" label
    or the welcome heading).
"""

import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class HomePage(BasePage):
    """Actions and assertions scoped to the Guru99 Manager home page."""

    # ── Locators ─────────────────────────────────────────────────────────────
    # The home page shows a table with "Manager Id: <uid>" in the main frame.
    # The left nav has links: "New Customer", "Edit Customer", etc.
    # The page title says "Guru99 Bank Manager HomePage".

    # Welcome / manager identifier visible only on the home page
    _MANAGER_LINK      = (By.PARTIAL_LINK_TEXT, "Manager")
    _NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    # A reliable unique element: the left-nav frame or main content
    # We use the "New Customer" link as the home-page anchor
    _HOME_ANCHOR       = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    # ── Queries ──────────────────────────────────────────────────────────────

    def wait_until_loaded(self) -> None:
        """Block until the home page's anchor element is visible."""
        self.find_visible(self._HOME_ANCHOR)
        logger.info("Home page loaded (anchor element found)")

    def is_manager_link_displayed(self) -> bool:
        """Return True if a 'Manager' link/text is visible on the page."""
        return self.is_displayed(self._MANAGER_LINK)

    def is_new_customer_link_displayed(self) -> bool:
        """Return True if the 'New Customer' navigation link is visible."""
        return self.is_displayed(self._NEW_CUSTOMER_LINK)

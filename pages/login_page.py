"""
pages/login_page.py
~~~~~~~~~~~~~~~~~~~
Page Object for the Guru99 Bank login page (https://demo.guru99.com/V4/).

Locators verified against the live page HTML:
  - User ID field : name="uid"
  - Password field: name="password"
  - Login button  : name="btnLogin"  (input type="submit" value="LOGIN")
  - Reset button  : name="btnReset"  (input type="reset"  value="RESET")
"""

import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    """Actions and assertions scoped to the Guru99 login page."""

    # ── Locators ─────────────────────────────────────────────────────────────
    _USER_ID_FIELD    = (By.NAME, "uid")
    _PASSWORD_FIELD   = (By.NAME, "password")
    _LOGIN_BUTTON     = (By.NAME, "btnLogin")
    _RESET_BUTTON     = (By.NAME, "btnReset")

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    # ── Page actions ─────────────────────────────────────────────────────────

    def navigate(self, base_url: str) -> None:
        """Open the login page and wait for the User ID field to appear."""
        self.open(base_url)
        self.find(self._USER_ID_FIELD)   # wait until page is interactive
        logger.info("Login page loaded")

    def enter_user_id(self, user_id: str) -> None:
        """Type *user_id* into the User ID field."""
        self.type_text(self._USER_ID_FIELD, user_id)

    def enter_password(self, password: str) -> None:
        """Type *password* into the Password field."""
        self.type_text(self._PASSWORD_FIELD, password)

    def click_login(self) -> None:
        """Click the LOGIN button."""
        self.click(self._LOGIN_BUTTON)
        logger.info("LOGIN button clicked")

    def click_reset(self) -> None:
        """Click the RESET button."""
        self.click(self._RESET_BUTTON)
        logger.info("RESET button clicked")

    def login(self, user_id: str, password: str) -> None:
        """
        Convenience: enter credentials and submit the form.
        Does NOT navigate; call ``navigate()`` first.
        """
        self.enter_user_id(user_id)
        self.enter_password(password)
        self.click_login()

    # ── Queries ──────────────────────────────────────────────────────────────

    def get_user_id_field_value(self) -> str:
        """Return the current value of the User ID input field."""
        return self.get_attribute(self._USER_ID_FIELD, "value")

    def is_user_id_field_displayed(self) -> bool:
        """Return True if the User ID text field is visible."""
        return self.is_displayed(self._USER_ID_FIELD)

    def is_password_field_displayed(self) -> bool:
        """Return True if the Password text field is visible."""
        return self.is_displayed(self._PASSWORD_FIELD)

    def is_login_button_displayed(self) -> bool:
        """Return True if the LOGIN button is visible."""
        return self.is_displayed(self._LOGIN_BUTTON)

    def is_reset_button_displayed(self) -> bool:
        """Return True if the RESET button is visible."""
        return self.is_displayed(self._RESET_BUTTON)

    def get_login_button_label(self) -> str:
        """Return the visible label (value attribute) of the LOGIN button."""
        return self.get_attribute(self._LOGIN_BUTTON, "value")

    def get_reset_button_label(self) -> str:
        """Return the visible label (value attribute) of the RESET button."""
        return self.get_attribute(self._RESET_BUTTON, "value")

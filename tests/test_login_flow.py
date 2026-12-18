"""
tests/test_login_flow.py
~~~~~~~~~~~~~~~~~~~~~~~~
TC-3 : Successful login – field population + post-login navigation.
TC-4 : Validate home page title after login.
TC-5 : Validate home screen elements (Manager, New Customer links).

PRECONDITION: TestData.xlsx must contain real Guru99 credentials in row 2.
If the file is missing or still holds placeholder values, all three tests
are marked as FAILED with a clear human-readable message rather than a
cryptic Selenium error.
"""

import logging

import pytest

from utilities.excel_utils import ExcelUtils
from pages.home_page import HomePage
from config import config

logger = logging.getLogger(__name__)


# ── Credential fixture ────────────────────────────────────────────────────────

@pytest.fixture(scope="module")
def credentials():
    """
    Read credentials from TestData.xlsx.
    If the file is missing or contains placeholder data, pytest.fail() is called
    so all three tests in this module report a clear, informative failure.
    """
    try:
        user_id, password = ExcelUtils.read_credentials(config.TEST_DATA_FILE)
    except (FileNotFoundError, ValueError) as exc:
        pytest.fail(str(exc), pytrace=False)
    return user_id, password


# ── Helper: perform login and return a loaded HomePage ────────────────────────

def _do_login(login_page, credentials) -> HomePage:
    """Enter credentials and return a HomePage after navigation completes."""
    user_id, password = credentials
    login_page.login(user_id, password)

    home = HomePage(login_page.driver)
    home.wait_until_loaded()
    return home


# ── Tests ─────────────────────────────────────────────────────────────────────

@pytest.mark.smoke
@pytest.mark.ui
@pytest.mark.login
class TestLoginFlow:
    """End-to-end login flow tests (require real credentials in TestData.xlsx)."""

    # ── TC-3 ─────────────────────────────────────────────────────────────────

    def test_tc3_successful_login(self, login_page, credentials):
        """
        TC-3: Enter credentials from Excel, verify the User ID field was populated,
        then confirm the browser navigated to the manager home page.

        Assertions
        ----------
        (a) User ID field value == value read from Excel (field was actually populated).
        (b) After LOGIN, page title changes to HOME_PAGE_TITLE.
        (c) After LOGIN, a home-page-only element is displayed.
        """
        user_id, password = credentials

        # Enter credentials (do NOT click login yet)
        login_page.enter_user_id(user_id)
        login_page.enter_password(password)

        # (a) Verify the field was actually populated
        actual_uid_value = login_page.get_user_id_field_value()
        assert actual_uid_value == user_id, (
            f"TC-3 FAILED – User ID field value mismatch after typing.\n"
            f"  Expected : '{user_id}'\n"
            f"  Actual   : '{actual_uid_value}'"
        )
        logger.info("TC-3 (a): User ID field populated correctly with '%s'", user_id)

        # Submit login
        login_page.click_login()

        # (b) & (c) Verify navigation to home page
        home = HomePage(login_page.driver)
        home.wait_until_loaded()

        actual_title = home.get_title()
        expected_title = config.HOME_PAGE_TITLE
        assert actual_title == expected_title, (
            f"TC-3 FAILED – Home page title mismatch after login.\n"
            f"  Expected : '{expected_title}'\n"
            f"  Actual   : '{actual_title}'"
        )

        assert home.is_new_customer_link_displayed(), (
            "TC-3 FAILED – 'New Customer' link not visible after login; "
            "home page may not have loaded correctly."
        )
        logger.info("TC-3: Successful login confirmed.")

    # ── TC-4 ─────────────────────────────────────────────────────────────────

    def test_tc4_home_page_title(self, login_page, credentials):
        """
        TC-4: Perform login via the page-object method, then assert
        the page title equals HOME_PAGE_TITLE from .env.
        """
        home = _do_login(login_page, credentials)

        actual_title = home.get_title()
        expected_title = config.HOME_PAGE_TITLE

        assert actual_title == expected_title, (
            f"TC-4 FAILED – Home page title mismatch.\n"
            f"  Expected : '{expected_title}'\n"
            f"  Actual   : '{actual_title}'"
        )
        logger.info("TC-4: Home page title verified: '%s'", actual_title)

    # ── TC-5 ─────────────────────────────────────────────────────────────────

    def test_tc5_home_page_elements(self, login_page, credentials):
        """
        TC-5: Perform login, then assert that the 'Manager' and
        'New Customer' links are present and displayed on the home screen.
        """
        home = _do_login(login_page, credentials)

        assert home.is_manager_link_displayed(), (
            "TC-5 FAILED – 'Manager' link/text is not displayed on the home page."
        )
        assert home.is_new_customer_link_displayed(), (
            "TC-5 FAILED – 'New Customer' link is not displayed on the home page."
        )
        logger.info("TC-5: Home page elements 'Manager' and 'New Customer' verified.")

"""
tests/test_login_page.py
~~~~~~~~~~~~~~~~~~~~~~~~
TC-1 : Validate the login page title.
TC-2 : Validate that all required UI elements are present and displayed.

These tests do NOT require credentials and must pass immediately.
"""

import pytest


@pytest.mark.smoke
@pytest.mark.ui
@pytest.mark.login
class TestLoginPage:
    """Tests that verify the login page in isolation (no credentials needed)."""

    # ── TC-1 ─────────────────────────────────────────────────────────────────

    def test_tc1_login_page_title(self, login_page, settings):
        """
        TC-1: Launch browser, navigate to BASE_URL, assert page title.

        Expected : LOGIN_PAGE_TITLE from .env  ("Guru99 Bank Home Page")
        """
        actual_title = login_page.get_title()
        expected_title = settings.LOGIN_PAGE_TITLE

        assert actual_title == expected_title, (
            f"TC-1 FAILED – Login page title mismatch.\n"
            f"  Expected : '{expected_title}'\n"
            f"  Actual   : '{actual_title}'"
        )

    # ── TC-2 ─────────────────────────────────────────────────────────────────

    def test_tc2_login_page_ui_elements(self, login_page):
        """
        TC-2: Assert that the User ID field, Password field, LOGIN button,
        and RESET button are all present and displayed on the login page.
        Button labels are verified against their visible value attribute.
        """
        # --- Text fields ---
        assert login_page.is_user_id_field_displayed(), (
            "TC-2 FAILED – User ID text field is not displayed on the login page."
        )
        assert login_page.is_password_field_displayed(), (
            "TC-2 FAILED – Password text field is not displayed on the login page."
        )

        # --- Buttons: existence + visible label ---
        assert login_page.is_login_button_displayed(), (
            "TC-2 FAILED – LOGIN button is not displayed on the login page."
        )
        assert login_page.is_reset_button_displayed(), (
            "TC-2 FAILED – RESET button is not displayed on the login page."
        )

        login_label = login_page.get_login_button_label()
        reset_label = login_page.get_reset_button_label()

        assert login_label.upper() == "LOGIN", (
            f"TC-2 FAILED – LOGIN button label mismatch.\n"
            f"  Expected : 'LOGIN'\n"
            f"  Actual   : '{login_label}'"
        )
        assert reset_label.upper() == "RESET", (
            f"TC-2 FAILED – RESET button label mismatch.\n"
            f"  Expected : 'RESET'\n"
            f"  Actual   : '{reset_label}'"
        )

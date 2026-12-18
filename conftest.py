"""
conftest.py
~~~~~~~~~~~
Shared pytest fixtures for the entire test suite.

Fixtures
--------
settings     : Loaded config values (base_url, browser, headless, titles …)
driver       : Function-scoped WebDriver; quits after every test.
login_page   : LoginPage instance with the browser already open to BASE_URL.
"""

import logging
import os
from pathlib import Path

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from config import config
from utilities.driver_factory import DriverFactory
from pages.login_page import LoginPage
from pages.home_page import HomePage

logger = logging.getLogger(__name__)

# Ensure the runtime directories exist before the session starts
Path("reports").mkdir(exist_ok=True)
Path("screenshots").mkdir(exist_ok=True)


# ── Config fixture ────────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def settings():
    """
    Return the validated config module so tests can read BASE_URL, titles, etc.
    Config validation (missing/unsupported vars) happens at import time in config.py;
    any error surfaces here before the first test runs.
    """
    return config


# ── Driver fixture ────────────────────────────────────────────────────────────

@pytest.fixture(scope="function")
def driver(settings) -> WebDriver:
    """
    Create a WebDriver for the configured browser, yield it to the test,
    then quit it in teardown regardless of test outcome.
    """
    drv = DriverFactory.get_driver(
        browser=settings.BROWSER,
        headless=settings.HEADLESS,
    )
    logger.info("Driver started (%s)", settings.BROWSER)
    yield drv
    logger.info("Quitting driver")
    drv.quit()


# ── Page-object fixtures ──────────────────────────────────────────────────────

@pytest.fixture(scope="function")
def login_page(driver, settings) -> LoginPage:
    """
    Return a LoginPage already navigated to BASE_URL.
    Use this in tests that start from the login screen.
    """
    page = LoginPage(driver)
    page.navigate(settings.BASE_URL)
    return page


@pytest.fixture(scope="function")
def home_page(driver) -> HomePage:
    """Return a bare HomePage instance (not yet navigated; login flow does that)."""
    return HomePage(driver)


# ── Screenshot-on-failure hook ────────────────────────────────────────────────

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture a screenshot into screenshots/ and attach it to the HTML report on failure."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        drv: WebDriver | None = item.funcargs.get("driver")
        if drv is None:
            return

        screenshots_dir = Path("screenshots")
        screenshots_dir.mkdir(exist_ok=True)

        # Sanitise test name for use as a filename
        safe_name = item.nodeid.replace("/", "_").replace("::", "__").replace(" ", "_")
        screenshot_path = screenshots_dir / f"{safe_name}.png"

        try:
            drv.save_screenshot(str(screenshot_path))
            logger.info("Screenshot saved: %s", screenshot_path)
        except Exception as exc:
            logger.warning("Could not save screenshot: %s", exc)
            return

        # Attach to pytest-html report if the plugin is active
        extras_attr = getattr(report, "extras", None)
        if extras_attr is None:
            report.extras = []
        try:
            from pytest_html import extras  # type: ignore
            report.extras.append(extras.image(str(screenshot_path)))
        except ImportError:
            pass

"""
utilities/driver_factory.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Creates a Selenium WebDriver instance for Chrome or Edge.
Selenium Manager (bundled since Selenium 4.6) handles driver downloads
automatically — no manual chromedriver/msedgedriver setup required.
"""

import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

logger = logging.getLogger(__name__)


class DriverFactory:
    """Factory that returns a configured WebDriver based on the requested browser."""

    @staticmethod
    def get_driver(browser: str, headless: bool = False) -> webdriver.Remote:
        """
        Instantiate and return a WebDriver.

        Parameters
        ----------
        browser : str
            'chrome' or 'edge' (case-insensitive; config.py already lower-cases it).
        headless : bool
            When True, runs the browser without a visible window.

        Returns
        -------
        webdriver.Chrome | webdriver.Edge
        """
        browser = browser.lower().strip()
        logger.info("Creating %s driver (headless=%s)", browser, headless)

        if browser == "chrome":
            options = ChromeOptions()
            if headless:
                options.add_argument("--headless=new")
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-extensions")
            # Suppress Chrome logging noise in the console
            options.add_experimental_option("excludeSwitches", ["enable-logging"])
            driver = webdriver.Chrome(options=options)

        elif browser == "edge":
            options = EdgeOptions()
            if headless:
                options.add_argument("--headless=new")
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            driver = webdriver.Edge(options=options)

        else:
            # config.py validates this, but guard anyway
            raise ValueError(
                f"[DriverFactory] Unsupported browser: '{browser}'. "
                "Use 'chrome' or 'edge'."
            )

        driver.maximize_window()
        logger.info("%s driver created successfully", browser)
        return driver

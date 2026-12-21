import glob
import os
import shutil

import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService


class DriverFactory:
    """Фабрика драйверов для кроссбраузерных тестов."""

    @classmethod
    @allure.step("Создать драйвер браузера {browser_name}")
    def create(cls, browser_name):
        if browser_name == "chrome":
            return cls._create_chrome()
        if browser_name == "firefox":
            return cls._create_firefox()
        raise ValueError(f"Неподдерживаемый браузер: {browser_name}")

    @staticmethod
    def _create_chrome():
        options = ChromeOptions()
        options.binary_location = os.environ.get("CHROME_BINARY") or shutil.which(
            "google-chrome"
        )
        arguments = [
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--window-size=1440,1000",
        ]
        if DriverFactory._headless_enabled():
            arguments.insert(0, "--headless=new")
        for argument in arguments:
            options.add_argument(argument)
        driver_path = os.environ.get("CHROMEDRIVER_PATH")
        service = ChromeService(executable_path=driver_path) if driver_path else ChromeService()
        driver = webdriver.Chrome(options=options, service=service)
        DriverFactory._configure(driver)
        return driver

    @staticmethod
    def _create_firefox():
        options = FirefoxOptions()
        options.binary_location = DriverFactory._firefox_binary()
        if DriverFactory._headless_enabled():
            options.add_argument("-headless")
        options.add_argument("--width=1440")
        options.add_argument("--height=1000")
        driver_path = os.environ.get("GECKODRIVER_PATH") or shutil.which("geckodriver")
        service = (
            FirefoxService(executable_path=driver_path)
            if driver_path
            else FirefoxService()
        )
        driver = webdriver.Firefox(options=options, service=service)
        DriverFactory._configure(driver)
        return driver

    @staticmethod
    def _headless_enabled():
        return os.environ.get("HEADLESS", "0").lower() in {"1", "true", "yes"}

    @staticmethod
    def _firefox_binary():
        configured = os.environ.get("FIREFOX_BINARY")
        if configured:
            return configured
        snap_binaries = glob.glob("/snap/firefox/current/usr/lib/firefox/firefox")
        if snap_binaries:
            return snap_binaries[0]
        return shutil.which("firefox")

    @staticmethod
    def _configure(driver):
        driver.set_page_load_timeout(30)
        driver.implicitly_wait(0)

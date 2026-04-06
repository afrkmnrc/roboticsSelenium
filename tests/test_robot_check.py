import os
import time
import urllib.request

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


SELENIUM_REMOTE_URL = os.getenv("SELENIUM_REMOTE_URL", "http://localhost:4444")
TEST_APP_URL = os.getenv("TEST_APP_URL", "http://localhost:8000")


def wait_for_selenium(timeout=60):
    wait_for_url(f"{SELENIUM_REMOTE_URL.rstrip('/')}/status", timeout=timeout)


def wait_for_url(url, timeout=30):
    deadline = time.time() + timeout
    last_error = None

    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2) as response:
                if response.status < 500:
                    return
        except Exception as exc:
            last_error = exc
        time.sleep(1)

    raise RuntimeError(f"Timed out waiting for {url}: {last_error}")


@pytest.fixture
def driver():
    wait_for_selenium()

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-features=HttpsFirstBalancedModeAutoEnable,HttpsFirstModeV2,HttpsOnlyMode,HttpsUpgrades")

    deadline = time.time() + 45
    last_error = None

    while time.time() < deadline:
        try:
            browser = webdriver.Remote(
                command_executor=SELENIUM_REMOTE_URL,
                options=options,
            )
            break
        except Exception as exc:
            last_error = exc
            time.sleep(1)
    else:
        raise RuntimeError(f"Could not connect to Selenium: {last_error}")

    try:
        yield browser
    finally:
        browser.quit()


def test_robot_check_page_updates_result(driver):
    wait_for_url(TEST_APP_URL)

    driver.get(TEST_APP_URL)

    assert driver.title == "Selenium Docker Demo"
    driver.find_element(By.ID, "name").send_keys("Ahmet")
    driver.find_element(By.ID, "run-check").click()

    result = WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "result"),
            "Selenium reached the page for Ahmet.",
        )
    )

    assert result is True

"""Standalone Selenium demo runner.

Use this when you want a simple script instead of pytest:

    SELENIUM_REMOTE_URL=http://localhost:4444 TEST_APP_URL=http://localhost:8000 python robotics_try.py
"""

import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


SELENIUM_REMOTE_URL = os.getenv("SELENIUM_REMOTE_URL", "http://localhost:4444")
TEST_APP_URL = os.getenv("TEST_APP_URL", "http://localhost:8000")


def main():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-features=HttpsFirstBalancedModeAutoEnable,HttpsFirstModeV2,HttpsOnlyMode,HttpsUpgrades")

    driver = webdriver.Remote(command_executor=SELENIUM_REMOTE_URL, options=options)
    try:
        driver.get(TEST_APP_URL)
        driver.find_element(By.ID, "name").send_keys("Ahmet")
        driver.find_element(By.ID, "run-check").click()

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(
                (By.ID, "result"),
                "Selenium reached the page for Ahmet.",
            )
        )
        print("Selenium demo passed.")
    finally:
        driver.quit()
        time.sleep(0.2)


if __name__ == "__main__":
    main()

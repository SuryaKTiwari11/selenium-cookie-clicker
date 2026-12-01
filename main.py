"""Automated practice script for Cookie Clicker using Selenium WebDriver.

This script demonstrates explicit waits, browser setup, locators, exception
handling, cookies/local-storage cleanup, and a small Selenium automation loop.
"""

# Import Selenium's high-level Chrome WebDriver implementation.
from selenium import webdriver
# Import By so elements can be located by stable HTML attributes such as IDs.
from selenium.webdriver.common.by import By
# Import WebDriverWait to retry an expected condition instead of sleeping.
from selenium.webdriver.support.ui import WebDriverWait
# Import expected_conditions for readable, reusable wait conditions.
from selenium.webdriver.support import expected_conditions as EC
# Import time to measure how long the practice run should execute.
import time


# Store the website URL in a constant so it is easy to update in one place.
GAME_URL = "https://orteil.dashnet.org/cookieclicker/"
# Store the big cookie element ID used by Cookie Clicker.
COOKIE_ID = "bigCookie"
# Store the cookie counter element ID used by Cookie Clicker.
COOKIE_COUNT_ID = "cookies"
# Store the shared prefix of the building-price element IDs.
PRODUCT_PRICE_PREFIX = "productPrice"
# Store the shared prefix of the building element IDs.
PRODUCT_PREFIX = "product"


def clear_browser_and_game_state(driver: webdriver.Chrome) -> None:
    """Clear browser cookies and Cookie Clicker's local storage, then reload."""
    # Delete cookies that belong to the currently loaded website.
    driver.delete_all_cookies()
    # Clear local storage to reset saved game data when supported by the site.
    driver.execute_script("window.localStorage.clear();")
    # Clear session storage because it may also contain session-only game state.
    driver.execute_script("window.sessionStorage.clear();")
    # Reload the page so the Cookie Clicker game starts from a clean browser state.
    driver.refresh()


def choose_english_language(driver: webdriver.Chrome) -> None:
    """Choose English if the game's first-run language dialog is displayed."""
    try:
        # Wait up to five seconds for an element whose visible text contains English.
        english_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'English')]"))
        )
        # Click the language button to move from setup to the game.
        english_button.click()
    except Exception:
        # The dialog is optional, so continue if it is absent or navigation has advanced.
        pass


def parse_cookie_count(driver: webdriver.Chrome) -> int:
    """Read the cookie counter and convert text such as '1,234' to an integer."""
    # Wait until the cookie counter is visible before trying to read it.
    counter = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, COOKIE_COUNT_ID))
    )
    # The counter text starts with the number and may include a description after it.
    number_text = counter.text.split()[0]
    # Remove comma separators and convert the remaining value to an integer.
    return int(number_text.replace(",", "").replace(".", ""))


def run_cookie_clicker(duration_seconds: int = 30) -> None:
    """Run the automation for a bounded time instead of an accidental infinite loop."""
    # Selenium Manager supplies a compatible Chrome driver when no local driver is configured.
    driver = webdriver.Chrome()

    try:
        # Open the Cookie Clicker website to create a real browser session.
        driver.get(GAME_URL)
        # Clear cookies and local/session storage, which is the purpose of this reset helper.
        clear_browser_and_game_state(driver)
        # Select English only if the initial language dialog appears.
        choose_english_language(driver)
        # Explicitly wait for the main cookie element instead of assuming it loaded.
        cookie = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.ID, COOKIE_ID))
        )
        # Record the end time for the bounded automation run.
        end_time = time.time() + duration_seconds

        # Continue clicking until the selected duration has elapsed.
        while time.time() < end_time:
            # Click the big cookie once for this loop iteration.
            cookie.click()

            try:
                # Convert the displayed cookie balance into an integer.
                cookies_count = parse_cookie_count(driver)

                # Inspect the first four available Cookie Clicker buildings.
                for index in range(4):
                    try:
                        # Read the price of the building at the current index.
                        price_text = driver.find_element(
                            By.ID, PRODUCT_PRICE_PREFIX + str(index)
                        ).text.replace(",", "")
                        # Skip prices that are not plain numeric values.
                        if not price_text.isdigit():
                            continue

                        # Convert the building price from text to an integer.
                        building_price = int(price_text)

                        # Purchase when the current cookie balance covers the price.
                        if cookies_count >= building_price:
                            # Locate the building element and click it once.
                            driver.find_element(
                                By.ID, PRODUCT_PREFIX + str(index)
                            ).click()
                            # Purchase at most one building per main-loop iteration.
                            break
                    except Exception:
                        # Ignore an unavailable or temporarily changing building element.
                        continue
            except (ValueError, TypeError):
                # Ignore a counter value that Cookie Clicker has not rendered as a number.
                continue
    except Exception as error:
        # Print unexpected setup or browser errors so failures are visible.
        print(f"Automation failed: {error}")
        raise
    finally:
        # Always close the browser and release WebDriver resources.
        driver.quit()


# Run only when this file is executed directly, not when imported as a module.
if __name__ == "__main__":
    # Execute a 30-second automation practice run.
    run_cookie_clicker(duration_seconds=30)
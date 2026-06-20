import os
from time import sleep
from dotenv import load_dotenv
from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException, \
    StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

# ==============================================================================
# ENVIRONMENT VARIABLES SETUP
# ==============================================================================
# Create a file named '.env' in the same folder as this script and add your details:
# EMAIL="your_instagram_username_or_email"
# PASSWORD="your_instagram_password"
# INSTAGRAM_URL="https://www.instagram.com/"
# INSTAGRAM_LOGIN_URL="https://www.instagram.com/accounts/login/"
# ==============================================================================

load_dotenv()

SIMILAR_ACCOUNT = "chefsteps"  # put name of the account whose instragram followers you are interested to follow

EMAIL = os.environ["EMAIL"]
PASSWORD = os.environ["PASSWORD"]
INSTAGRAM_URL = os.environ["INSTAGRAM_URL"]
INSTAGRAM_LOGIN_URL = os.environ["INSTAGRAM_LOGIN_URL"]


class InstaFollower:
    """A bot class designed to log into Instagram and follow users from a target account."""

    def __init__(self):
        print("Initializing Chrome WebDriver...")
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 5)

    def login(self):
        """Navigates to the login page, enters credentials, and handles CAPTCHAs/Pop-ups."""
        print("Navigating to Instagram login page...")
        self.driver.get(INSTAGRAM_LOGIN_URL)
        sleep(2.2)

        email_input = self.wait.until(
            ec.presence_of_element_located((By.XPATH, '//*[@id="_R_32d9lplcldcpbn6b5ipamH1_"]')))
        password_input = self.wait.until(
            ec.presence_of_element_located((By.XPATH, '//*[@id="_R_33d9lplcldcpbn6b5ipamH1_"]')))

        print(f"Attempting to log in as: {EMAIL}")
        email_input.send_keys(EMAIL)
        password_input.send_keys(PASSWORD, Keys.ENTER)

        sleep(4)

        print("Checking for reCAPTCHA or security checkpoints...")

        while True:
            current_url = self.driver.current_url

            # Check if we hit the specific recaptcha/challenge URLs based on your screenshot
            if any(keyword in current_url for keyword in ["auth_platform", "recaptcha", "challenge", "checkpoint"]):
                print("   Action Required: Security check detected. Please solve the reCAPTCHA in the browser...")
                sleep(4)

            # Check if we are still sitting on the exact login URL (processing delay)
            elif current_url == INSTAGRAM_LOGIN_URL:
                print("   Waiting for login to process...")
                sleep(4)

            # If the URL changes to anything else (main feed, target page, or secondary profile screen)
            else:
                break

        print("Login/Challenge passed! Checking post-CAPTCHA destination...")
        sleep(4)  # Give the redirect a moment to fully render the new DOM
        # ==============================================================================
        # NEW DYNAMIC POST-CAPTCHA ROUTING
        # ==============================================================================

        # We use find_elements (plural) to safely check for existence without crashing
        continue_btns = self.driver.find_elements(By.XPATH, "//span[contains(text(), 'Continue')]")

        # Based on your screenshot, the input is name="email". We also check "username" just in case Meta swaps it.
        re_login_emails = self.driver.find_elements(By.XPATH, "//input[@name='email' or @name='username']")

        # Scenario 1: The "Continue" button screen
        if len(continue_btns) > 0:
            print("   -> Scenario 1: 'Continue' profile screen detected. Clicking 'Continue'...")
            continue_btns[0].click()

            password_confirm_input = self.wait.until(
                ec.presence_of_element_located((By.NAME, "pass"))
            )
            print("   -> Entering password for secondary confirmation...")
            password_confirm_input.send_keys(PASSWORD, Keys.ENTER)

            sleep(5.1)
            print("   Secondary login successful!")

        # Scenario 2: The Full Re-Login screen
        elif len(re_login_emails) > 0:
            print("   -> Scenario 2: Full re-login screen detected. Entering credentials again...")
            re_login_emails[0].send_keys(EMAIL)

            # The password field on this specific screen uses name="password"
            re_login_passwords = self.driver.find_elements(By.NAME, "pass")
            if len(re_login_passwords) > 0:
                print("   -> Entering password...")
                re_login_passwords[0].send_keys(PASSWORD, Keys.ENTER)

            sleep(5.1)
            print("   Re-login successful!")

        # Scenario 3: Skipped straight to the feed
        else:
            print("   -> Scenario 3: Proceeded directly to main feed. No extra login required.")

        # ==============================================================================

        # Handle the "Save Your Login Info?" popup
        print("Checking for 'Save Your Login Info' popup...")
        try:
            save_info_btn = self.wait.until(
                ec.element_to_be_clickable(
                    (By.XPATH, "//div[contains(text(), 'Not now') or contains(text(), 'Not Now')]")
                )
            )
            save_info_btn.click()
            print("   -> Clicked 'Not now' on Save Info popup.")
        except TimeoutException:
            print("   -> No 'Save Info' popup detected.")

        sleep(3.1)

        # Handle the "Turn on notifications?" popup
        print("Checking for 'Turn on notifications' popup...")
        try:
            notifications_btn = self.wait.until(
                ec.element_to_be_clickable(
                    (By.XPATH, "//button[contains(text(), 'Not Now')]")
                )
            )
            notifications_btn.click()
            print("   -> Clicked 'Not Now' on Notifications popup.")
        except TimeoutException:
            print("   -> No 'Notifications' popup detected.")

        sleep(5.1)

    def find_followers(self):
        """Navigates to the target account and opens their follower list."""
        print(f"Navigating to {SIMILAR_ACCOUNT}'s profile...")
        self.driver.get(f"{INSTAGRAM_URL}{SIMILAR_ACCOUNT}/followers")
        sleep(4.1)

        print("Opening the followers list...")
        followers_btn = self.wait.until(
            ec.element_to_be_clickable(
                (By.XPATH, "//span[contains(text(), ' followers')]")
            )
        )
        followers_btn.click()

        print("Locating the scrollable follower container...")
        popup_element = self.wait.until(
            ec.presence_of_element_located((
                By.XPATH,
                '//div[contains(@class, "x6nl9eh x1a5l9x9 x7vuprf x1mg3h75 '
                'x1lliihq x1iyjqo2 xs83m0k xz65tgg x1rife3k x1n2onr6")]'
            ))
        )

        print("⬇ Scrolling down to load more followers...")
        for i in range(3):  # you can change this number based how many follower you want to load
            self.driver.execute_script(
                "arguments[0].scrollTop = arguments[0].scrollHeight;",
                popup_element
            )
            print(f"   -> Scroll {i + 1} complete.")
            sleep(2)

    def follow(self):
        """Iterates through the loaded followers and clicks the 'Follow' buttons."""
        print("Locating all 'Follow' buttons currently loaded...")
        all_buttons = self.driver.find_elements(By.XPATH, value="//button[.//div[text()='Follow']]")

        print(f"Found {len(all_buttons)} accounts to follow. Starting sequence...")

        count = 0
        for button in all_buttons:
            try:
                button.click()
                count += 1
                print(f"   Followed account #{count} successfully.")
                sleep(1.1)
            except ElementClickInterceptedException:
                # If an invisible UI element intercepts the click, force it via JS.
                print(f"   UI Intercepted on account #{count + 1}. Forcing click via JavaScript...")
                self.driver.execute_script("arguments[0].click();", button)
                count += 1
                sleep(1.1)
            except StaleElementReferenceException:
                print("   Element became stale (DOM refreshed). Skipping to next user...")
                continue

        print("Finished following process! Bot run complete.")


# ==============================================================================
# SCRIPT EXECUTION
# ==============================================================================
if __name__ == "__main__":
    bot = InstaFollower()
    bot.login()
    bot.find_followers()
    bot.follow()
# Instagram Following Bot

A Python automation bot built with **Selenium** that logs into Instagram, opens another user's followers list, scrolls through the followers, and automatically follows the loaded accounts.

> **Disclaimer:** This project is for educational purposes only. Automating Instagram may violate Instagram's Terms of Service and can result in temporary or permanent account restrictions. Use this project responsibly and at your own risk.

---

## Features

* Secure login using environment variables (`.env`)
* Automatic Instagram login
* Detects and waits for security challenges (reCAPTCHA/checkpoints)
* Supports Instagram's secondary login verification after CAPTCHA
* Automatically dismisses:

  * "Save Your Login Info?"
  * "Turn on Notifications"
* Opens any public account's follower list
* Scrolls to load additional followers
* Automatically follows loaded accounts
* Handles common Selenium exceptions without crashing
* Keeps Chrome open after execution for easier debugging

---

## Practice Version

This repository also includes a **Share-a-Naan Following Bot**.

Share-a-Naan is a mock Instagram website created for the **100 Days of Python** course and was used to develop and test the automation before applying it to the real Instagram website.

The Share-a-Naan version follows the same overall workflow but targets the practice website instead of Instagram.

---

# Requirements

* Python 3.10+
* Google Chrome
* ChromeDriver compatible with your Chrome version

Install all dependencies:

```bash
pip install selenium python-dotenv
```

---

# Project Structure

```
instagram-following-bot/
│
├── instagram_following_bot.py
├── share_a_naan_following_bot.py
├── .env
├── .gitignore
└── README.md
```

---

# Environment Variables

Create a file named `.env` in the project folder.

Example:

```env
EMAIL=your_instagram_email_or_username
PASSWORD=your_instagram_password

INSTAGRAM_URL=https://www.instagram.com/
INSTAGRAM_LOGIN_URL=https://www.instagram.com/accounts/login/
```

The bot loads these values automatically using `python-dotenv`.

Never upload your `.env` file to GitHub.

---

# Choosing the Target Account

Near the top of the script you'll find:

```python
SIMILAR_ACCOUNT = "chefsteps"
```

Replace `"chefsteps"` with the username whose followers you want to browse.

Example:

```python
SIMILAR_ACCOUNT = "natgeo"
```

The bot will then:

1. Open that profile
2. Open their followers list
3. Scroll through the list
4. Follow the loaded accounts

---

# Running the Bot

Run:

```bash
python instagram_following_bot.py
```

The bot will automatically:

* Open Chrome
* Log into Instagram
* Wait for security verification if necessary
* Handle Instagram popups
* Open the target account's followers
* Scroll through the follower list
* Click the available **Follow** buttons

---

# Handling reCAPTCHA / Security Challenges

Instagram frequently displays security checks to prevent automated logins.

If a reCAPTCHA or checkpoint appears:

1. Complete the verification manually in the browser.
2. Do **not** close the browser.
3. Once the verification is complete, simply wait.

The script continuously checks whether the security page has been completed.

When Instagram redirects you back to your account, the bot automatically resumes execution without requiring any additional input.

If Instagram requests a second password confirmation after the CAPTCHA, the bot detects the page and automatically enters your password.

In most cases, this is the **only manual interaction** required during execution.

---

# Error Handling

The bot includes several safeguards to improve reliability.

### ElementClickInterceptedException

If another UI element blocks a Follow button, the bot retries the click using JavaScript.

---

### StaleElementReferenceException

If Instagram refreshes part of the page while following users, the bot skips that user and continues with the remaining accounts.

---

### TimeoutException

If optional popups such as:

* Save Login Info
* Notifications

do not appear, the bot simply continues running without stopping.

---

# Responsible Usage

Instagram actively monitors automated activity.

Running this script excessively may cause your account to be:

* temporarily restricted
* asked to complete additional security checks
* temporarily blocked from following users
* flagged as suspicious

For safer usage:

* Follow only a small number of users during each run.
* Avoid running the bot repeatedly in a short period.
* Ideally use it only once (or at most twice) in a session.
* After using the bot, spend a few minutes using Instagram normally (scrolling your feed, viewing stories, liking posts, etc.) to make your activity appear more natural.

No automation can guarantee protection from Instagram's anti-bot systems.

---

# Notes

Instagram frequently changes its HTML structure.

If the bot suddenly stops working, some XPath or CSS selectors may need to be updated.

This is normal for Selenium projects that automate third-party websites.

---

# Technologies Used

* Python
* Selenium
* Chrome WebDriver
* python-dotenv

---

# Disclaimer

This project was created for educational purposes to practice browser automation using Selenium.

The author is not responsible for any account restrictions resulting from the use of this software.

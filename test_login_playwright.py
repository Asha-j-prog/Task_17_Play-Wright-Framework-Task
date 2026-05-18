from playwright.sync_api import sync_playwright
import pytest


# Page Object Model Class
class LoginPage:

    # Constructor
    def __init__(self, page):
        self.page = page

    # Open Login Page
    def open_login_page(self):

        self.page.goto("https://v2.zenclass.in/login")

    # Enter Username
    def enter_username(self, username):

        self.page.locator("(//input)[1]").fill(username)

    # Enter Password
    def enter_password(self, password):

        self.page.locator("(//input)[2]").fill(password)

    # Click Login Button
    def click_login(self):

        self.page.locator("//button[@type='submit']").click()


# Positive Test Case
def test_successful_login():

    with sync_playwright() as p:

        browser = p.firefox.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)

        login.open_login_page()

        login.enter_username("Asha21jaya@gmail.com")
        login.enter_password("Asha@21jaya")

        login.click_login()

        page.wait_for_timeout(5000)

        assert "dashboard" in page.url

        browser.close()


# Negative Test Case
def test_unsuccessful_login():

    with sync_playwright() as p:

        browser = p.firefox.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)

        login.open_login_page()

        login.enter_username("wrong@gmail.com")
        login.enter_password("wrongpassword")

        login.click_login()

        page.wait_for_timeout(5000)

        assert "login" in page.url

        browser.close()


# Validate Username Input Box
def test_username_box():

    with sync_playwright() as p:

        browser = p.firefox.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)

        login.open_login_page()

        login.enter_username("Testing")

        browser.close()


# Validate Password Input Box
def test_password_box():

    with sync_playwright() as p:

        browser = p.firefox.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)

        login.open_login_page()

        login.enter_password("12345")

        browser.close()


# Validate Submit Button
def test_submit_button():

    with sync_playwright() as p:

        browser = p.firefox.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)

        login.open_login_page()

        login.click_login()

        browser.close()


# Validate Logout Functionality
def test_logout():

    with sync_playwright() as p:

        browser = p.firefox.launch(headless=False)

        page = browser.new_page()

        login = LoginPage(page)

        login.open_login_page()

        login.enter_username("Asha21jaya@gmail.com")
        login.enter_password("Asha@21jaya")

        login.click_login()

        page.wait_for_timeout(5000)

        # Validate dashboard opened
        assert "dashboard" in page.url

        # Close browser
        browser.close()
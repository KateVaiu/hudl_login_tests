import pytest

from pathlib import Path
from pytest_bdd import scenarios, given, when, then, parsers
from selenium.webdriver.remote.webdriver import WebDriver
from pages.login_page import LoginPage
from pages.home_page import HomePage
from ui_text import ErrorText
from testdata import random_wrong_password

# Bind feature
FEATURE_PATH = Path(__file__).parent.parent / "features" / "login.feature"
scenarios(str(FEATURE_PATH))

# Page fixtures
@pytest.fixture
def login_page(driver: WebDriver) -> LoginPage:
    return LoginPage(driver)

@pytest.fixture
def home_page(driver: WebDriver) -> HomePage:
    return HomePage(driver)

# --- Given ---
@given("I am on the login page")
def open_login(env, login_page):
    login_page.open_login_flow(env["base_url"])

# --- When / And ---
@when("I log in with valid credentials")
def enter_valid_credentials(env, login_page):
    login_page.enter_valid_email(env["valid_email"])
    login_page.click_continue(required=True)  
    login_page.enter_valid_password(env["valid_password"])
    login_page.click_continue(required=True)  

@when("I enter valid email")
def enter_valid_email(env, login_page):
    login_page.enter_valid_email(env["valid_email"])

@when('I enter invalid email "{email}"')  
@when(parsers.parse('I enter invalid email "{email}"')) 
def enter_invalid_email(login_page, email):
    login_page.enter_email(email)

@when("I enter valid password")
def enter_password(env, login_page):
    login_page.enter_valid_password(env["valid_password"])

@when("I enter invalid password")
def step_enter_invalid_password(env, login_page):
    pwd = random_wrong_password(env.get("valid_password"))
    login_page.enter_password(pwd)

@when("I click Continue")
def click_continue(login_page):
    login_page.click_continue(required=True)

# --- Then ---
@then("I should be logged in")
def assert_logged_in(home_page):
    ok = home_page.is_logged_in(timeout=25)
    assert ok, f"Expected to be logged in. Current URL: {home_page.driver.current_url}"

@then("I should see a login error")
def assert_login_error(login_page):
    txt = login_page.get_error_text(timeout=10)
    assert ErrorText.INVALID_EMAIL in txt, f"Unexpected error text.\nExpected contains: {ErrorText.INVALID_EMAIL!r}\nActual: {txt!r}"

@then("I should see an empty password error")
def assert_empty_password_error(login_page):
    txt = login_page.get_error_text(timeout=10)
    assert ErrorText.EMPTY_PASSWORD in txt, f"Unexpected error text.\nExpected contains: {ErrorText.EMPTY_PASSWORD!r}\nActual: {txt!r}"

@then("I should see an invalid credentials error")
def assert_invalid_credentials_error(login_page):
    txt = login_page.get_error_text(timeout=10)
    assert ErrorText.INVALID_CREDENTIALS in txt, f"Unexpected error text.\nExpected contains: {ErrorText.INVALID_CREDENTIALS!r}\nActual: {txt!r}"
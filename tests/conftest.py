import pytest
from playwright.sync_api import Page

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

PASSWORD = "secret_sauce"  # public demo password shown on the login page

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
ONESIE = "Sauce Labs Onesie"


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1366, "height": 768}}


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page).open()


def _login_as(page: Page, username: str) -> InventoryPage:
    LoginPage(page).open().login(username, PASSWORD)
    return InventoryPage(page)


@pytest.fixture
def inventory(page: Page) -> InventoryPage:
    """Logged in as a regular customer, on the products page."""
    return _login_as(page, "standard_user")


@pytest.fixture
def login_as(page: Page):
    return lambda username: _login_as(page, username)


@pytest.fixture
def cart(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout(page: Page) -> CheckoutPage:
    return CheckoutPage(page)

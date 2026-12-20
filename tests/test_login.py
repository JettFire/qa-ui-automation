import pytest
from playwright.sync_api import expect

from tests.conftest import PASSWORD


@pytest.mark.smoke
def test_standard_user_can_log_in(login_page, page):
    login_page.login("standard_user", PASSWORD)

    expect(page).to_have_url("/inventory.html")
    expect(page.locator('[data-test="title"]')).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password, error",
    [
        pytest.param("locked_out_user", PASSWORD,
                     "Epic sadface: Sorry, this user has been locked out.", id="locked-user"),
        pytest.param("standard_user", "wrong_password",
                     "Epic sadface: Username and password do not match any user in this service",
                     id="wrong-password"),
        pytest.param("", PASSWORD, "Epic sadface: Username is required", id="empty-username"),
        pytest.param("standard_user", "", "Epic sadface: Password is required", id="empty-password"),
    ],
)
def test_login_is_rejected_with_clear_error(login_page, page, username, password, error):
    login_page.login(username, password)

    expect(login_page.error).to_have_text(error)
    expect(page).to_have_url("/")


def test_protected_page_is_not_available_without_login(page):
    page.goto("/inventory.html")

    expect(page.locator('[data-test="error"]')).to_contain_text(
        "You can only access '/inventory.html' when you are logged in"
    )


def test_user_can_log_out(inventory, page):
    inventory.logout()

    expect(page).to_have_url("/")
    page.goto("/inventory.html")
    expect(page.locator('[data-test="error"]')).to_be_visible()

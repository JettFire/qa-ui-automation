import pytest
from playwright.sync_api import expect

from tests.conftest import BACKPACK, BIKE_LIGHT


@pytest.mark.smoke
def test_end_to_end_purchase(inventory, cart, checkout, page):
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)
    inventory.open_cart()
    cart.checkout()

    checkout.fill_info("Oleksiy", "Didenko", "79000")
    checkout.finish()

    expect(checkout.complete_header).to_have_text("Thank you for your order!")
    expect(checkout.cart_badge).to_be_hidden()


def test_order_totals_are_calculated_correctly(inventory, cart, checkout):
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)
    inventory.open_cart()
    cart.checkout()
    checkout.fill_info("Oleksiy", "Didenko", "79000")

    amounts = checkout.amounts()

    assert amounts["subtotal"] == pytest.approx(amounts["items"])
    assert amounts["total"] == pytest.approx(amounts["subtotal"] + amounts["tax"])
    assert amounts["tax"] == pytest.approx(round(amounts["subtotal"] * 0.08, 2))


@pytest.mark.parametrize(
    "first, last, postal, error",
    [
        pytest.param("", "Didenko", "79000", "Error: First Name is required", id="no-first-name"),
        pytest.param("Oleksiy", "", "79000", "Error: Last Name is required", id="no-last-name"),
        pytest.param("Oleksiy", "Didenko", "", "Error: Postal Code is required", id="no-postal-code"),
    ],
)
def test_checkout_form_validation(inventory, cart, checkout, page, first, last, postal, error):
    inventory.add_to_cart(BACKPACK)
    inventory.open_cart()
    cart.checkout()

    checkout.fill_info(first, last, postal)

    expect(checkout.error).to_have_text(error)
    expect(page).to_have_url("/checkout-step-one.html")


@pytest.mark.xfail(reason="BUG-UI-03: problem_user cannot type into the Last Name field", strict=True)
def test_problem_user_can_complete_checkout(login_as, cart, checkout):
    inventory = login_as("problem_user")
    inventory.add_to_cart(BACKPACK)
    inventory.open_cart()
    cart.checkout()

    checkout.fill_info("Oleksiy", "Didenko", "79000")

    expect(checkout.finish_button).to_be_visible(timeout=3000)

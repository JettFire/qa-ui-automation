import pytest
from playwright.sync_api import expect

from tests.conftest import BACKPACK, BIKE_LIGHT, ONESIE


@pytest.mark.smoke
def test_add_product_updates_badge_and_cart(inventory, cart):
    inventory.add_to_cart(BACKPACK)

    assert inventory.cart_count() == 1
    inventory.open_cart()
    assert cart.names() == [BACKPACK]


def test_add_several_products(inventory, cart):
    for product in (BACKPACK, BIKE_LIGHT, ONESIE):
        inventory.add_to_cart(product)

    assert inventory.cart_count() == 3
    inventory.open_cart()
    assert sorted(cart.names()) == sorted([BACKPACK, BIKE_LIGHT, ONESIE])


def test_remove_product_from_catalog_page(inventory):
    inventory.add_to_cart(BACKPACK)
    inventory.remove_from_cart(BACKPACK)

    expect(inventory.cart_badge).to_be_hidden()


def test_remove_product_from_cart_page(inventory, cart):
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)
    inventory.open_cart()

    cart.remove(BACKPACK)

    assert cart.names() == [BIKE_LIGHT]
    assert cart.cart_count() == 1


def test_cart_is_kept_after_page_reload(inventory, page):
    inventory.add_to_cart(BACKPACK)

    page.reload()

    assert inventory.cart_count() == 1


def test_continue_shopping_returns_to_catalog(inventory, cart, page):
    inventory.open_cart()
    cart.continue_shopping_button.click()

    expect(page).to_have_url("/inventory.html")

import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_catalog_shows_six_products_with_name_price_and_image(inventory):
    expect(inventory.items).to_have_count(6)
    assert all(name.strip() for name in inventory.names())
    assert all(price > 0 for price in inventory.prices())
    expect(inventory.item_images).to_have_count(6)


@pytest.mark.parametrize(
    "option, key, reverse",
    [
        pytest.param("az", "names", False, id="name-a-to-z"),
        pytest.param("za", "names", True, id="name-z-to-a"),
        pytest.param("lohi", "prices", False, id="price-low-to-high"),
        pytest.param("hilo", "prices", True, id="price-high-to-low"),
    ],
)
def test_sorting(inventory, option, key, reverse):
    inventory.sort_by(option)

    values = getattr(inventory, key)()
    assert values == sorted(values, reverse=reverse)


def test_product_details_match_catalog(inventory, page):
    name = inventory.names()[0]
    price = inventory.prices()[0]

    inventory.open_product(name)

    expect(page.locator('[data-test="inventory-item-name"]')).to_have_text(name)
    expect(page.locator('[data-test="inventory-item-price"]')).to_have_text(f"${price}")


# --- known defects on the "problem_user" account -------------------------------

@pytest.mark.xfail(reason="BUG-UI-01: problem_user sees the same image for every product", strict=True)
def test_problem_user_sees_unique_product_images(login_as):
    inventory = login_as("problem_user")

    images = inventory.image_sources()
    assert len(set(images)) == len(images)


@pytest.mark.xfail(reason="BUG-UI-02: sorting does nothing for problem_user", strict=True)
def test_problem_user_can_sort_by_price(login_as):
    inventory = login_as("problem_user")

    inventory.sort_by("lohi")

    prices = inventory.prices()
    assert prices == sorted(prices)

import re

from playwright.sync_api import Page

from pages.base_page import BasePage


def _money(text: str) -> float:
    return float(re.search(r"\$([\d.]+)", text).group(1))


class CheckoutPage(BasePage):
    """Covers the three checkout steps: your info -> overview -> complete."""

    path = "/checkout-step-one.html"

    def __init__(self, page: Page):
        super().__init__(page)
        # step one
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.error = page.locator('[data-test="error"]')
        # step two (overview)
        self.item_prices = page.locator('[data-test="inventory-item-price"]')
        self.subtotal = page.locator('[data-test="subtotal-label"]')
        self.tax = page.locator('[data-test="tax-label"]')
        self.total = page.locator('[data-test="total-label"]')
        self.finish_button = page.locator('[data-test="finish"]')
        # complete
        self.complete_header = page.locator('[data-test="complete-header"]')

    def fill_info(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_button.click()

    def amounts(self) -> dict:
        return {
            "items": sum(_money(p) for p in self.item_prices.all_inner_texts()),
            "subtotal": _money(self.subtotal.inner_text()),
            "tax": _money(self.tax.inner_text()),
            "total": _money(self.total.inner_text()),
        }

    def finish(self):
        self.finish_button.click()

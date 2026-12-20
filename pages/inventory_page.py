from playwright.sync_api import Page

from pages.base_page import BasePage


def _slug(product_name: str) -> str:
    return product_name.lower().replace(" ", "-")


class InventoryPage(BasePage):
    path = "/inventory.html"

    def __init__(self, page: Page):
        super().__init__(page)
        self.title = page.locator('[data-test="title"]')
        self.items = page.locator('[data-test="inventory-item"]')
        self.item_names = page.locator('[data-test="inventory-item-name"]')
        self.item_prices = page.locator('[data-test="inventory-item-price"]')
        self.item_images = page.locator(".inventory_item_img img")
        self.sort_select = page.locator('[data-test="product-sort-container"]')

    def sort_by(self, option: str):
        """option: az | za | lohi | hilo"""
        self.sort_select.select_option(option)

    def names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def prices(self) -> list[float]:
        return [float(p.replace("$", "")) for p in self.item_prices.all_inner_texts()]

    def image_sources(self) -> list[str]:
        return [img.get_attribute("src") for img in self.item_images.all()]

    def add_to_cart(self, product_name: str):
        self.page.locator(f'[data-test="add-to-cart-{_slug(product_name)}"]').click()

    def remove_from_cart(self, product_name: str):
        self.page.locator(f'[data-test="remove-{_slug(product_name)}"]').click()

    def open_product(self, product_name: str):
        self.item_names.filter(has_text=product_name).click()

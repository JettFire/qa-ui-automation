from playwright.sync_api import Locator, Page


class BasePage:
    """Common elements and helpers shared by all pages."""

    path = "/"

    def __init__(self, page: Page):
        self.page = page
        self.cart_badge: Locator = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link: Locator = page.locator('[data-test="shopping-cart-link"]')
        self.menu_button: Locator = page.locator("#react-burger-menu-btn")
        self.logout_link: Locator = page.locator('[data-test="logout-sidebar-link"]')

    def open(self):
        self.page.goto(self.path)
        return self

    def cart_count(self) -> int:
        return int(self.cart_badge.inner_text()) if self.cart_badge.is_visible() else 0

    def open_cart(self):
        self.cart_link.click()

    def logout(self):
        self.menu_button.click()
        self.logout_link.click()

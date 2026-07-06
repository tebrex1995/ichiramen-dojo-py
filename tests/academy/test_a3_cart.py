from playwright.sync_api import Page, expect

def test_cart_starts_empty(page: Page):
    page.goto("/dojo/app/index.html")
    # TODO: click the cart button (its accessible name is "Shopping cart")
    expect(page.get_by_text("Your cart is empty.")).to_be_visible()

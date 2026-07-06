from playwright.sync_api import Page, expect
from pages.menu_page import MenuPage
from pages.cart_component import CartComponent


def test_remove_one_bowl_from_cart(page: Page):
    page.goto("/dojo/app/index.html")
    menu = MenuPage(page)
    cart = CartComponent(page)

    menu.add_bowl("Miso Ramen")
    menu.add_bowl("Tonkotsu")
    cart.open()

    # Both bowls are in the cart, count reads 2.
    expect(cart.count).to_have_text("2")
    expect(cart.line_item("Miso Ramen")).to_be_visible()

    # Remove one through the component; the panel updates.
    cart.remove("Miso Ramen")
    expect(cart.count).to_have_text("1")
    expect(cart.line_item("Miso Ramen")).to_be_hidden()

from playwright.sync_api import expect


def two_item_cart(page):
    page.goto("/dojo/app/index.html")
    page.get_by_role("button", name="Add Miso Ramen to cart").click()
    page.get_by_role("button", name="Add Tonkotsu to cart").click()
    page.get_by_role("button", name="Shopping cart").click()


def test_drag_to_reorder(page):
    two_item_cart(page)

    order = page.get_by_test_id("cart-order")
    first = page.get_by_test_id("cart-item-0")
    second = page.get_by_test_id("cart-item-1")

    # TODO: one line is missing. Drag the first row onto the second:
    #       first.drag_to(second)

    expect(order).to_have_value("tonkotsu,miso-ramen", timeout=3000)

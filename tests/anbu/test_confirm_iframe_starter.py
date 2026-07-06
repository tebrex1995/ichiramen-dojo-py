from playwright.sync_api import expect


def place_order(page):
    page.goto("/dojo/app/index.html")
    page.get_by_role("button", name="Add Miso Ramen to cart").click()
    page.get_by_role("button", name="Shopping cart").click()
    page.get_by_role("button", name="Checkout").click()
    page.get_by_label("Full name").fill("Naruto Uzumaki")
    page.get_by_label("Delivery address", exact=True).fill("Konoha Village, Gate 4")
    page.get_by_label("Phone number").fill("0700000000")
    page.get_by_role("button", name="Place order").click()


def test_confirm_iframe_continue(page):
    place_order(page)

    # TODO: the heading is INSIDE the #confirmFrame iframe. A plain page locator
    #       cannot see in. Wrap it in the frame:
    #       page.frame_locator("#confirmFrame").get_by_role("heading", name="Order Confirmed!")
    heading = page.get_by_role("heading", name="Order Confirmed!")  # wrong: main frame
    expect(heading).to_be_visible(timeout=3000)

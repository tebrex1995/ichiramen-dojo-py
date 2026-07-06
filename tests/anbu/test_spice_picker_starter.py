from playwright.sync_api import expect


def open_checkout_form(page):
    # Real preamble: add a bowl, open the cart, click Checkout.
    # Only after this is the checkout form (and the spice picker) visible.
    page.goto("/dojo/app/index.html")
    page.get_by_role("button", name="Add Miso Ramen to cart").click()
    page.get_by_role("button", name="Shopping cart").click()
    # TODO: one line is missing. The spice picker only appears after Checkout:
    #       page.get_by_role("button", name="Checkout").click()


def test_spice_picker_inside_shadow_dom(page):
    open_checkout_form(page)

    picker = page.get_by_test_id("spice-picker")
    expect(picker).to_be_visible(timeout=3000)  # picker stays hidden -> times out

from playwright.sync_api import Page, expect


def price_locator(page, dish_name):
    card = page.get_by_role("listitem").filter(has_text=dish_name)
    return card.locator(".ry-ramen-price")


def test_miso_price_shown(page: Page):
    page.goto("/dojo/app/index.html")
    dish = "Miso Ramen"
    # TODO: build the expected price string with an f-string.
    #       Miso Ramen costs 13.50 dollars. The card shows it as "$13.50".
    #       Replace the empty string below using an f-string.
    expected = ""
    expect(price_locator(page, dish)).to_have_text(expected)

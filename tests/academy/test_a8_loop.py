from playwright.sync_api import Page, expect


def test_adding_three_bowls_updates_count(page: Page):
    page.goto("/dojo/app/index.html")
    bowls = ["Miso Ramen", "Tonkotsu", "Shoyu"]
    # TODO: loop over each bowl name in the list and click its
    #       "Add <bowl> to cart" button. Use a for loop.
    expect(page.get_by_test_id("cart-count")).to_have_text("3")

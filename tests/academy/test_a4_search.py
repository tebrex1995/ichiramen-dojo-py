from playwright.sync_api import Page, expect

def test_search_filters_to_miso(page: Page):
    page.goto("/dojo/app/index.html")
    # TODO: type "miso" into the search box so only Miso Ramen remains
    expect(page.get_by_role("heading", name="Miso Ramen")).to_be_visible()
    expect(page.get_by_role("heading", name="Tonkotsu")).to_be_hidden()

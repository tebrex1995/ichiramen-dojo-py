from playwright.sync_api import Page, expect

def test_menu_heading_visible(page: Page):
    page.goto("/dojo/app/index.html")
    # TODO: fix the name below so `heading` describes the real heading
    #       that reads "Tonight's Bowls". "REPLACE ME" matches nothing.
    heading = page.get_by_role("heading", name="REPLACE ME")
    expect(heading).to_be_visible()

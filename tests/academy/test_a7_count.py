from playwright.sync_api import Page


def test_four_customizable_bowls(page: Page):
    page.goto("/dojo/app/index.html")
    customize_buttons = page.get_by_role("button", name="Customize")
    # TODO: read how many elements this locator matches.
    #       Use .count() on the locator.
    count = 0
    assert count == 4

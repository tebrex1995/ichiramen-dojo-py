from playwright.sync_api import expect


def test_flash_deal_shows_mocked_data(page):
    page.route(
        # TODO: this glob has a typo and never matches /api/flash-deal.
        #       Fix it to "**/api/flash-deal" so the route intercepts.
        "**/api/flashdeal",  # wrong: missing the hyphen
        lambda route: route.fulfill(
            json={"item": "Miso Ramen", "price": 9.99, "delay": 0}
        ),
    )
    page.goto("/dojo/app/index.html?async=on")

    banner = page.get_by_test_id("flash-deal")
    expect(banner).to_be_visible(timeout=5000)
    expect(banner).to_contain_text("Miso Ramen")
    expect(banner).to_contain_text("$9.99")

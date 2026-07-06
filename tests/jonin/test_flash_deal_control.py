from playwright.sync_api import expect


def test_flash_deal_falls_back_without_mock(page):
    # No page.route. The seam 404s, the SUT falls back to Tonkotsu $10.00.
    page.goto("/dojo/app/index.html?async=on")

    banner = page.get_by_test_id("flash-deal")
    expect(banner).to_be_visible(timeout=5000)
    expect(banner).to_contain_text("Tonkotsu")
    expect(banner).to_contain_text("$10.00")
    expect(banner).not_to_contain_text("Miso Ramen")

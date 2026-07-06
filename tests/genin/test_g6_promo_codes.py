import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize("code, message", [
    ("RAMEN10", "10% discount applied!"),
    # TODO: FREESHIP shows a different success message. Fill in the exact
    #       text the app shows for FREESHIP (replace the empty string).
    ("FREESHIP", ""),
    ("NARUTO", "$5 discount applied!"),
])
def test_promo_code_message(page: Page, code, message):
    page.goto("/dojo/app/index.html")
    page.get_by_role("button", name="Add Miso Ramen to cart").click()
    page.get_by_role("button", name="Shopping cart").click()
    page.get_by_role("button", name="Checkout").click()
    page.get_by_label("Promo code").fill(code)
    page.get_by_role("button", name="Apply").click()
    expect(page.get_by_test_id("promo-message")).to_have_text(message)

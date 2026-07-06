from playwright.sync_api import Page, expect


def test_capture_logged_in_state(page: Page):
    page.goto("/dojo/app/index.html")
    page.get_by_role("button", name="Log in").click()
    page.get_by_label("Username").fill("naruto")
    page.get_by_label("Password").fill("ramen")
    page.get_by_role("button", name="Sign in").click()
    expect(page.get_by_test_id("member-bar")).to_be_visible()
    page.context.storage_state(path="auth/state.json")

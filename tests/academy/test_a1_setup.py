from playwright.sync_api import Page, expect

def test_app_loads(page: Page):
    # TODO: open IchiRamen. Use page.goto with the app's relative path.
    expect(page).to_have_title(
        "Playwright Practice App | IchiRamen - Automate a Real Web App"
    )

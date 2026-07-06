from playwright.sync_api import Page, BrowserContext, Browser, expect


def test_builtin_fixtures_are_related(page: Page, context: BrowserContext, browser: Browser):
    page.goto("/dojo/app/index.html")
    expect(page.get_by_role("heading", name="Tonight's Bowls")).to_be_visible()
    # TODO: the page lives inside the context. Replace None so this checks that
    #       page.context is the same context fixture you were handed.
    #       assert page.context is context
    assert None is context
    assert context.browser is browser

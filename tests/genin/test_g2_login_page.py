from playwright.sync_api import Page, expect
from pages.login_page_g2 import LoginPage


def test_login_page_object_builds(page: Page):
    page.goto("/dojo/app/index.html")
    login = LoginPage(page)
    # The class built without error: the four login locators now live in one place.
    assert isinstance(login, LoginPage)
    # The page still works the plain way; the class did not break anything.
    expect(page.get_by_role("button", name="Log in")).to_be_visible()

from playwright.sync_api import Page, expect
from pages.login_page_g3 import LoginPage


def test_login_method(page: Page):
    page.goto("/dojo/app/index.html")
    login = LoginPage(page)
    login.login("naruto", "ramen")
    expect(page.get_by_test_id("member-bar")).to_be_visible()

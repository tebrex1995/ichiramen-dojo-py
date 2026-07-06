import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.menu_page import MenuPage


@pytest.fixture
def logged_in_menu(page: Page):
    page.goto("/dojo/app/index.html")
    LoginPage(page).login("naruto", "ramen")
    # TODO: a fixture hands back a value with `return`. Return a MenuPage
    #       built on this page so the test receives a ready page object.
    #       return MenuPage(page)


def test_member_adds_a_bowl(logged_in_menu):
    logged_in_menu.add_bowl("Miso Ramen")
    expect(logged_in_menu.cart_count).to_have_text("1")

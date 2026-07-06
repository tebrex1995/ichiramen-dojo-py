from playwright.sync_api import Page, expect
from pages.login_page_g4 import LoginPage
from pages.menu_page_g4 import MenuPage


def test_member_adds_a_bowl(page: Page):
    page.goto("/dojo/app/index.html")
    login = LoginPage(page)
    menu = MenuPage(page)

    login.login("naruto", "ramen")
    expect(login.member_bar).to_be_visible()

    menu.add_bowl("Miso Ramen")
    expect(menu.cart_count).to_have_text("1")

from playwright.sync_api import Page, expect


def test_login_from_dict(page: Page):
    page.goto("/dojo/app/index.html")
    # TODO: store the member's password in this dict. The valid member is
    #       username "naruto", password "ramen". Replace the empty string.
    member = {"username": "naruto", "password": ""}
    page.get_by_role("button", name="Log in").click()
    page.get_by_label("Username").fill(member["username"])
    page.get_by_label("Password").fill(member["password"])
    page.get_by_role("button", name="Sign in").click()
    expect(page.get_by_test_id("member-bar")).to_be_visible()

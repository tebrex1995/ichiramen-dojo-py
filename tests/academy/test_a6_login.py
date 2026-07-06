from playwright.sync_api import Page, expect


def check_member_bar(page, username, password):
    page.goto("/dojo/app/index.html")
    page.get_by_role("button", name="Log in").click()
    page.get_by_label("Username").fill(username)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Sign in").click()
    # TODO: a real member (username "naruto") should see the member bar;
    #       anyone else should not. Fill in the condition for the if.
    if False:
        expect(page.get_by_test_id("member-bar")).to_be_visible()
    else:
        expect(page.get_by_test_id("member-bar")).to_be_hidden()


def test_member_bar_reflects_who_logged_in(page: Page):
    # wrong user first (no session cookie set yet), then the real member
    check_member_bar(page, "sasuke", "ramen")   # else-branch: bar hidden
    check_member_bar(page, "naruto", "ramen")   # if-branch: bar visible

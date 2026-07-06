import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize("username, password, expect_member", [
    ("naruto", "ramen", True),
    # TODO: a wrong password must NOT show the member bar. Fix the expected
    #       value below from True to the correct boolean for this row.
    ("naruto", "wrong", True),
    ("sasuke", "ramen", False),
])
def test_login_rows(page: Page, username, password, expect_member):
    page.goto("/dojo/app/index.html")
    page.get_by_role("button", name="Log in").click()
    page.get_by_label("Username").fill(username)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Sign in").click()
    member_bar = page.get_by_test_id("member-bar")
    if expect_member:
        expect(member_bar).to_be_visible()
    else:
        expect(member_bar).to_be_hidden()

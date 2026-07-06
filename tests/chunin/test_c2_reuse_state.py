import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    # TODO: reuse the captured session. Add "storage_state": "auth/state.json"
    #       to the returned dict so this context starts already logged in.
    return {**browser_context_args}


def test_member_bar_without_logging_in(page: Page):
    page.goto("/dojo/app/index.html")
    expect(page.get_by_test_id("member-bar")).to_be_visible()

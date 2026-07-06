class LoginPage:
    # TODO: __init__ needs the page handed to it so it can build locators.
    #       Add the page parameter:  def __init__(self, page):
    def __init__(self):
        open_button = page.get_by_role("button", name="Log in")
        username = page.get_by_label("Username")
        password = page.get_by_label("Password")
        submit = page.get_by_role("button", name="Sign in")

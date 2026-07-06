class LoginPage:
    def __init__(self, page):
        self.page = page
        self.open_button = page.get_by_role("button", name="Log in")
        self.username = page.get_by_label("Username")
        self.password = page.get_by_label("Password")
        # TODO: store the "Sign in" submit button on self so login() can click it.
        #       self.submit = page.get_by_role("button", name="Sign in")
        self.submit = None

    def login(self, username, password):
        self.open_button.click()
        self.username.fill(username)
        self.password.fill(password)
        self.submit.click()

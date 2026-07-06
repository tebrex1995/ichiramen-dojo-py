class CartComponent:
    def __init__(self, page):
        self.page = page
        self.panel = page.get_by_label("Cart panel")
        self.open_button = page.get_by_role("button", name="Shopping cart")
        self.count = page.get_by_test_id("cart-count")

    def open(self):
        self.open_button.click()

    def remove(self, bowl_name):
        # TODO: click the "Remove <bowl_name> from cart" button INSIDE the
        #       panel. Scope it to self.panel so it does not match elsewhere.
        #       self.panel.get_by_role("button", name=f"Remove {bowl_name} from cart").click()
        pass

    def line_item(self, bowl_name):
        return self.panel.get_by_text(bowl_name, exact=True)

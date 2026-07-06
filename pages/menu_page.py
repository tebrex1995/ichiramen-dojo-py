class MenuPage:
    def __init__(self, page):
        self.page = page
        self.cart_count = page.get_by_test_id("cart-count")

    def add_bowl(self, bowl_name):
        self.page.get_by_role("button", name=f"Add {bowl_name} to cart").click()

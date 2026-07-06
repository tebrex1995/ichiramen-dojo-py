class MenuPage:
    def __init__(self, page):
        self.page = page
        self.cart_count = page.get_by_test_id("cart-count")

    def add_bowl(self, bowl_name):
        # TODO: click the "Add <bowl_name> to cart" button for this bowl.
        #       Build the name with an f-string, the way you did in Academy A8.
        pass

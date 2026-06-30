class CartService:
    def add_item(self, cart, item):
        cart.items.append(item)
        print(f"{item.name} added to cart")

    def remove_item(self, cart, item_id):
        for item in cart.items:
            if item.item_id == item_id:
                cart.items.remove(item)
                print(f"{item.name} removed from cart")
                return
        print("Item not found")

    def view_cart(self, cart):
        print("\nCart Items:")
        for item in cart.items:
            print(f"{item.name} - Rs.{item.price}")

    def get_items(self, cart):
        return cart.items
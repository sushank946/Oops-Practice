class OrderService:
    def create_order(self, order):
        order.status = "PLACED"
        print(f"\nOrder {order.order_id} placed successfully")

    def cancel_order(self, order):
        if order.status == "DELIVERED":
            print("Delivered order cannot be cancelled")
        else:
            order.status = "CANCELLED"
            print(f"Order {order.order_id} cancelled")

    def get_order_status(self, order):
        print(f"Order Status: {order.status}")
        return order.status
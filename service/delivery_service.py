class DeliveryService:
    def assign_delivery_partner(self, order):
        print(f"Delivery partner assigned for Order {order.order_id}")

    def track_delivery(self, order):
        print(f"Tracking delivery for Order {order.order_id}")

    def mark_as_delivered(self, order):
        order.status = "DELIVERED"
        print(f"Order {order.order_id} delivered successfully")
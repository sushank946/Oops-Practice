from model.item import Item
from model.cart import Cart
from model.order import Order

from service.cart_service import CartService
from service.order_service import OrderService
from service.pricing_service import PricingService
from service.delivery_service import DeliveryService
from service.payment_service import PaymentService
from service.notification_service import NotificationService
from payment.upi_payment import UpiPayment
from notification.email_notification import EmailNotification

def main():
    pizza = Item(1, "Pizza", 200)
    burger = Item(2, "Burger", 150)
    coke = Item(3, "Coke", 100)

    cart = Cart()
    cart_service = CartService()

    cart_service.add_item(cart, pizza)
    cart_service.add_item(cart, burger)
    cart_service.add_item(cart, coke)

    cart_service.view_cart(cart)
    order = Order(order_id=101,items=cart_service.get_items(cart))
    order_service = OrderService()
    order_service.create_order(order)

    pricing_service = PricingService()
    subtotal = pricing_service.calculate_subtotal(order.items)
    tax = pricing_service.calculate_tax(subtotal,5)
    delivery_fee = pricing_service.calculate_delivery_fee(distance=4)
    total = pricing_service.calculate_total(subtotal,tax,delivery_fee)
    delivery_service = DeliveryService()
    delivery_service.assign_delivery_partner(order)
    delivery_service.track_delivery(order)
    payment_service = PaymentService()
    payment_method = UpiPayment()
    payment_service.process_payment(payment_method,total)
    delivery_service.mark_as_delivered(order)
    notification_service = NotificationService()
    notification = EmailNotification()
    notification_service.send_notification(notification,"Your order has been delivered successfully")
    order_service.get_order_status(order)
if __name__ == "__main__":
    main()
from payment.payment_method import PaymentMethod

class UpiPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Paid using UPI: Rs.{amount}")
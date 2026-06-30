from payment.payment_method import PaymentMethod

class CardPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Paid using Card: Rs.{amount}")
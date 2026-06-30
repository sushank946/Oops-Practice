class PricingService:
    def calculate_subtotal(self, items):
        subtotal = sum(item.price for item in items)
        print(f"\nSubtotal: {subtotal}")
        return subtotal

    def calculate_tax(self, subtotal, tax_percent):
        tax = subtotal * (tax_percent / 100)
        print(f"Tax: {tax}")
        return tax

    def calculate_delivery_fee(self, distance):
        delivery_fee = distance * 10
        print(f"Delivery Fee: {delivery_fee}")
        return delivery_fee

    def calculate_total(self,subtotal,tax,delivery_fee,platform_fee=10):
        total = (
            subtotal
            + tax
            + delivery_fee
            + platform_fee
        )
        print(f"Total Amount: {total}")
        return total
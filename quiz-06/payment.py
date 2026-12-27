class PaymentGateway:
    def charge(self, amount):
        print(f"Charging ${amount}")
        return "SUCCESS"


class OrderProcessor:
    def __init__(self, gateway):
        self.gateway = gateway

    def process_order(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        return self.gateway.charge(amount)
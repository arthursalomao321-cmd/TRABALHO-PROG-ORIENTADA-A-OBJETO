from abc import ABC, abstractmethod


# Strategy: cada forma de pagamento implementa o método pay.
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class Pix(Payment):
    def pay(self, amount):
        print(f"\nPayment of $ {amount:.2f} completed via PIX!")
        return True


class CreditCard(Payment):
    def pay(self, amount):
        print(f"\nPayment of $ {amount:.2f} completed via CREDIT CARD!")
        return True

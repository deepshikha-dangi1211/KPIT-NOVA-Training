from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class Refund(ABC):
    @abstractmethod
    def refund(self):
        pass

class CardPayment(Payment, Refund):
    def pay(self):
        print("Payment done")

    def refund(self):
        print("Refund done")

class CashPayment(Payment):
    def pay(self):
        print("Cash payment done")

c = CashPayment()
c.pay()
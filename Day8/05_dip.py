from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self):
        pass

class UPI(PaymentMethod):
    def pay(self):
        print("UPI payment")

class Transaction:
    def __init__(self, payment):
        self.payment = payment

    def process(self):
        self.payment.pay()

t = Transaction(UPI())
t.process()
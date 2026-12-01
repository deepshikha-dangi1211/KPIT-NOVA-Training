class Payment:
    def pay(self):
        pass

class CardPayment(Payment):
    def pay(self):
        print("Card payment")

class UpiPayment(Payment):
    def pay(self):
        print("UPI payment")

def process(payment):
    payment.pay()

process(CardPayment())
process(UpiPayment())
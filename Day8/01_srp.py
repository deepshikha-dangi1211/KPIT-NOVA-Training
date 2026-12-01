class Transaction:
    def process(self):
        print("Transaction processed")

class TransactionLogger:
    def log(self):
        print("Transaction logged")

t = Transaction()
t.process()

l = TransactionLogger()
l.log()
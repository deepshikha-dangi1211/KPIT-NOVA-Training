class Transaction:
    def process(self):
        print("Processing transaction")

class OnlineTransaction(Transaction):
    def process(self):
        print("Processing online transaction")

def execute(t):
    t.process()

execute(Transaction())
execute(OnlineTransaction())
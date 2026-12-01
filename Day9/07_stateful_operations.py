class TransactionRepository:
    def __init__(self):
        self.data = []

    def save(self, transaction):
        self.data.append(transaction)

repo = TransactionRepository()

repo.save({"amount": 1000, "status": "SUCCESS"})
repo.save({"amount": 500, "status": "SUCCESS"})

print(repo.data)
def process(amount, operation):
    return operation(amount)

def add_fee(amount):
    return amount + 20

def discount(amount):
    return amount - 10

print(process(1000, add_fee))
print(process(1000, discount))
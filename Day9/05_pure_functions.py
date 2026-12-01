def validate(amount):
    return amount > 0

def calculate_fee(amount):
    return amount * 0.02

amount = 1000

print(validate(amount))
print(calculate_fee(amount))
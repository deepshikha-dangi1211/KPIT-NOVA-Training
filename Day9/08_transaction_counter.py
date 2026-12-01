def transaction_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

counter = transaction_counter()

print(counter())
print(counter())
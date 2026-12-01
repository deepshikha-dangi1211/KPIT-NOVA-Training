from functools import reduce

numbers = [1, 2, 3, 4, 5]

# map: Transform elements
squares = list(map(lambda x: x*x, numbers))

# filter: Select elements
even = list(filter(lambda x: x % 2 == 0, numbers))

# reduce: Combine elements
total = reduce(lambda a, b: a+b, numbers)

print(squares)
print(even)
print(total)
def add(x):
    return x + 5

def multiply(x):
    return x * 2

def compose(f, g):
    return lambda x: f(g(x))

result = compose(multiply, add)

print(result(10))
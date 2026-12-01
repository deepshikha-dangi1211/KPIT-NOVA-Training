class Vehicle:

    def __init__(self, model, year):
        self.model = model
        self.year = year

        if year < 1886:
            raise ValueError("Invalid vehicle year")


v1 = Vehicle("XUV700", 2025)

print(v1.model)
print(v1.year)
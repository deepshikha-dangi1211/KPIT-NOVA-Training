with open("vehicle.txt", "w", encoding="utf-8") as file:
    file.write("Model: Harrier\n")
    file.write("Year: 2024")

with open("vehicle.txt", "r", encoding="utf-8") as file:
    print(file.read())
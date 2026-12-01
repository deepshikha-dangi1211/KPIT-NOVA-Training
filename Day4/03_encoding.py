with open("vehicle.txt", "w", encoding="utf-8") as file:
    file.write("Vehicle: Nexon – Electric")

with open("vehicle.txt", "r", encoding="utf-8") as file:
    print(file.read())
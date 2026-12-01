# Write to file
file = open("vehicle.txt", "w", encoding="utf-8")
file.write("Vehicle: Nexon\n")
file.write("Fuel: Electric")
file.close()

# Read from file
file = open("vehicle.txt", "r", encoding="utf-8")
content = file.read()
print(content)
file.close()
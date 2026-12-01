import csv

vehicles = [
    ["Model", "Year", "Price"],
    ["Nexon", 2023, 800000],
    ["Punch", 2022, 600000],
    ["Harrier", 2024, 1500000]
]

with open("vehicles.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(vehicles)

print("CSV file created")
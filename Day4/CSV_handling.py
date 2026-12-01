import csv


def read_csv(filename):
    with open(filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def process_vehicles(vehicles):
    processed = []

    for vehicle in vehicles:
        try:
            year = int(vehicle["Year"])
            cost = float(vehicle["ServiceCost"])

            if year < 2020 or cost <= 0:
                continue

            vehicle["Year"] = year
            vehicle["ServiceCost"] = round(cost * 1.10, 2)

            processed.append(vehicle)

        except (ValueError, KeyError):
            continue

    return processed


vehicles = read_csv("vehicles.csv")
result = process_vehicles(vehicles)

with open("updated_vehicles.csv", "w", newline="", encoding="utf-8") as file:
    fields = ["Model", "Year", "ServiceCost"]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(result)

print("CSV data processed successfully")

for vehicle in result:
    print(vehicle)
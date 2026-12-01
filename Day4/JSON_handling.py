import json


def read_json(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


def process_vehicles(vehicles):
    result = []

    for vehicle in vehicles:
        try:
            model = vehicle["model"]
            year = int(vehicle["year"])
            cost = float(vehicle["service_cost"])

            if not model or year < 2020 or cost <= 0:
                continue

            vehicle["service_cost"] = round(cost * 1.10, 2)

            result.append(vehicle)

        except (ValueError, TypeError, KeyError):
            continue

    return result


vehicles = read_json("vehicles.json")
processed = process_vehicles(vehicles)

with open("updated_vehicles.json", "w", encoding="utf-8") as file:
    json.dump(processed, file, indent=4)

print("JSON data processed successfully")
print(processed)
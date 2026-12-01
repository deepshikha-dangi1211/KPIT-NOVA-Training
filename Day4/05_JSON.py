import json

vehicle = {
    "model": "Nexon",
    "year": 2023,
    "electric": True,
    "price": 800000
}

with open("vehicle.json", "w", encoding="utf-8") as file:
    json.dump(vehicle, file, indent=4)

print("JSON file created")
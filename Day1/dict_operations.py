vehicle = {
    "brand": "Tata",
    "model": "Nexon",
    "year": 2024,
    "fuel": "Petrol"
}

# Display dictionary
print("Vehicle:", vehicle)

# Access value
print("Model:", vehicle["model"])

# Add a new key
vehicle["colour"] = "Blue"
print("After adding:", vehicle)

# Update value
vehicle["year"] = 2025
print("After updating:", vehicle)

# Remove key
vehicle.pop("fuel")
print("After removing:", vehicle)

# Display keys and values
print("Keys:", vehicle.keys())
print("Values:", vehicle.values())
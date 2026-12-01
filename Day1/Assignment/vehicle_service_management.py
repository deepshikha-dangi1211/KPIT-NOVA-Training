# Vehicle Service Management System

print(" VEHICLE SERVICE SYSTEM ")

# Basic data types
vehicle_name = input("Enter vehicle name: ")
manufacturing_year = int(input("Enter manufacturing year: "))
vehicle_price = float(input("Enter vehicle price: "))
is_under_warranty = input("Under warranty? (yes/no): ").lower() == "yes"

# Dictionary
vehicle = {
    "name": vehicle_name,
    "year": manufacturing_year,
    "price": vehicle_price,
    "warranty": is_under_warranty
}

# List
services = ["Oil Change", "Brake Check", "Engine Check"]

print("\nAvailable Services:")
for service in services:
    print("-", service)

# Input service charges
labour_charge = float(input("Enter labour charge: "))
parts_charge = float(input("Enter parts charge: "))

if labour_charge < 0 or parts_charge < 0:
    print("Invalid service charges")

else:
    total_bill = labour_charge + parts_charge

    if vehicle["warranty"]:
        print("Vehicle is under warranty")

    if total_bill == 0:
        category = "No charges"
    elif total_bill <= 2000:
        category = "Basic Service"
    elif total_bill <= 5000:
        category = "Standard Service"
    else:
        category = "Premium Service"

    print("\n===== SERVICE DETAILS =====")
    print("Vehicle:", vehicle["name"])
    print("Manufacturing Year:", vehicle["year"])
    print("Vehicle Price:", vehicle["price"])
    print("Warranty:", vehicle["warranty"])
    print("Total Bill:", total_bill)
    print("Service Category:", category)
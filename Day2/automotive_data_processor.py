from functools import reduce

vehicles = [
    {"model": "Nexon", "price": 800000, "service_cost": 5000},
    {"model": "Punch", "price": 600000, "service_cost": 3000},
    {"model": "Harrier", "price": 1500000, "service_cost": 8000},
    {"model": "Altroz", "price": 700000, "service_cost": 4000},
    {"model": "Tiago", "price": 550000, "service_cost": 2500}
]


# Reusable function with default argument
def get_vehicles(vehicle_list, min_price=700000):
    return list(
        filter(
            lambda vehicle: vehicle["price"] >= min_price,
            vehicle_list
        )
    )


# Calculate discounted service cost
def calculate_discounted_cost(vehicle, discount=0.10):
    return vehicle["service_cost"] * (1 - discount)


# Extract models using map
def extract_models(vehicle_list):
    return list(
        map(lambda vehicle: vehicle["model"], vehicle_list)
    )


# Calculate total service revenue using reduce
def calculate_revenue(vehicle_list):
    return reduce(
        lambda total, vehicle: total + vehicle["service_cost"],
        vehicle_list,
        0
    )


# Keyword argument call
selected_vehicles = get_vehicles(
    vehicle_list=vehicles,
    min_price=700000
)

print("Selected Vehicles:")
print(extract_models(selected_vehicles))

print("\nDiscounted Service Costs:")

discounted_costs = list(
    map(
        lambda vehicle: calculate_discounted_cost(
            vehicle,
            discount=0.10
        ),
        selected_vehicles
    )
)

print(discounted_costs)

print("\nTotal Service Revenue:")
print(calculate_revenue(vehicles))
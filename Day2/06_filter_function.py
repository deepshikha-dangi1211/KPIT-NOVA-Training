vehicle_years = [2018, 2020, 2021, 2023, 2024]

new_vehicles = list(
    filter(lambda year: year > 2020, vehicle_years)
)

print("All Vehicle Years:", vehicle_years)
print("Newer Vehicles:", new_vehicles)
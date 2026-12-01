service_charges = [1000, 1500, 2000, 2500]

# Lambda with map
updated_charges = list(
    map(lambda charge: charge * 1.10, service_charges)
)

print("Original Charges:", service_charges)
print("Updated Charges:", updated_charges)
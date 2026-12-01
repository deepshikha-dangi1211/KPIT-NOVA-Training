from functools import reduce

service_charges = [1000, 1500, 2000, 2500]

total_bill = reduce(
    lambda total, charge: total + charge,
    service_charges
)

print("Service Charges:", service_charges)
print("Total Service Bill:", total_bill)
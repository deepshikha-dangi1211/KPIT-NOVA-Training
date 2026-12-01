def calculate_service_bill():

    def calculate_parts_cost():
        return 2500

    def calculate_labour_cost():
        return 1500

    parts = calculate_parts_cost()
    labour = calculate_labour_cost()

    total = parts + labour

    print("Parts Cost:", parts)
    print("Labour Cost:", labour)
    print("Total Bill:", total)


calculate_service_bill()
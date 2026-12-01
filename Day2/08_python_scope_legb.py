vehicle_type = "Electric"  # Global scope

def vehicle_report():
    service_center = "KPIT Auto Care"  # Enclosing scope

    def display_details():
        model = "Nexon EV"  # Local scope

        print("Model:", model)
        print("Service Center:", service_center)
        print("Vehicle Type:", vehicle_type)
        print("Number of characters:", len(model))  # Built-in

    display_details()

vehicle_report()
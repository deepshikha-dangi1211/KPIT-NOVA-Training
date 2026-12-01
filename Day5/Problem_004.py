
import ast

# 1. Validate vehicle data
def validate_vehicle_data(vehicle):

    required = {
        "battery": ["soc", "capacity_kwh", "consumption_kwh_100km"],
        "tyres": ["fl", "fr", "rl", "rr"],
        "thermal": ["coolant_c", "battery_c"],
        "maintenance": ["odometer_km", "last_service_km", "service_interval_km"],
        "diagnostics": ["active_dtcs"]
    }

    for section, fields in required.items():

        if section not in vehicle:
            return {"status": "INVALID", "field": section}

        for field in fields:
            if field not in vehicle[section]:
                return {"status": "INVALID", "field": section + "." + field}

            value = vehicle[section][field]

            if not isinstance(value, (int, float)) or isinstance(value, bool):
                return {"status": "INVALID", "field": section + "." + field}

            if section == "battery":
                if field == "soc" and not 0 <= value <= 100:
                    return {"status": "INVALID", "field": section + "." + field}
                if field != "soc" and value <= 0:
                    return {"status": "INVALID", "field": section + "." + field}

            elif section == "tyres" and value <= 0:
                return {"status": "INVALID", "field": section + "." + field}

            elif section == "maintenance" and value < 0:
                return {"status": "INVALID", "field": section + "." + field}

            elif section == "diagnostics" and value < 0:
                return {"status": "INVALID", "field": section + "." + field}

    if "trip" not in vehicle:
        return {"status": "INVALID", "field": "trip"}

    return {"status": "VALID"}


# 2. Estimate driving range
def estimate_driving_range(vehicle):
    battery = vehicle["battery"]

    soc = battery["soc"]
    capacity = battery["capacity_kwh"]
    consumption = battery["consumption_kwh_100km"]

    distance = capacity * soc / 100 * 100 / consumption

    return round(distance, 1)


# 3. Analyze tyre pressure
def analyze_tyre_pressure(vehicle):
    tyres = vehicle["tyres"]

    pressures = [
        tyres["fl"], tyres["fr"],
        tyres["rl"], tyres["rr"]
    ]

    spread = max(pressures) - min(pressures)

    if min(pressures) <= 0:
        status = "IMBALANCED"
    elif spread <= 3:
        status = "BALANCED"
    else:
        status = "IMBALANCED"

    return {"spread_psi": spread, "status": status}


# 4. Assess thermal safety
def assess_thermal_safety(vehicle):
    thermal = vehicle["thermal"]

    coolant = thermal["coolant_c"]
    battery = thermal["battery_c"]

    if coolant <= 95 and battery <= 45:
        return "NORMAL"

    elif coolant <= 105 and battery <= 55:
        return "WARNING"

    else:
        return "CRITICAL"


# 5. Check service status
def check_service_status(vehicle):
    maintenance = vehicle["maintenance"]

    remaining = (
        maintenance["service_interval_km"]
        - (maintenance["odometer_km"] - maintenance["last_service_km"])
    )

    if remaining > 1000:
        status = "NOT_DUE"

    elif remaining > 0:
        status = "DUE_SOON"

    else:
        status = "OVERDUE"

    return {"km_remaining": remaining, "status": status}


# 6. Calculate readiness score
def calculate_readiness_score(vehicle):

    score = 100

    battery = vehicle["battery"]
    tyres = vehicle["tyres"]
    thermal = vehicle["thermal"]
    diagnostics = vehicle["diagnostics"]

    # Battery deduction
    if battery["soc"] < 20:
        score -= 20

    # Tyre deduction
    for pressure in tyres.values():
        if pressure < 30 or pressure > 36:
            score -= 5

    # Thermal deduction
    thermal_status = assess_thermal_safety(vehicle)

    if thermal_status == "WARNING":
        score -= 15

    elif thermal_status == "CRITICAL":
        score -= 35

    # DTC deduction
    if diagnostics["active_dtcs"] > 0:
        score -= 10

    return max(0, score)


# 7. Recommend drive mode
def recommend_drive_mode(vehicle):

    score = vehicle["readiness"]["score"]
    soc = vehicle["battery"]["soc"]

    if score < 50:
        return "DO_NOT_DRIVE"

    elif score < 70 or soc < 15:
        return "RESTRICTED"

    elif score < 85 or soc < 35:
        return "ECO"

    else:
        return "NORMAL"


# 8. Update trip record
def update_trip_record(vehicle, trip_km, energy_used_kwh):

    battery = vehicle["battery"]
    maintenance = vehicle["maintenance"]

    new_soc = (
        battery["soc"]
        - (energy_used_kwh / battery["capacity_kwh"] * 100)
    )

    battery["soc"] = round(max(0, new_soc), 1)

    maintenance["odometer_km"] += trip_km

    vehicle["trip"]["distance_km"] = trip_km
    vehicle["trip"]["energy_used_kwh"] = energy_used_kwh

    return vehicle


# Main program
choice = int(input())

if choice != 0:

    vehicle = ast.literal_eval(input())

    while choice != 0:

        if choice == 1:
            print(validate_vehicle_data(vehicle))

        elif choice == 2:
            print(str(estimate_driving_range(vehicle)) + " km")

        elif choice == 3:
            print(analyze_tyre_pressure(vehicle))

        elif choice == 4:
            print(assess_thermal_safety(vehicle))

        elif choice == 5:
            print(check_service_status(vehicle))

        elif choice == 6:
            print(calculate_readiness_score(vehicle))

        elif choice == 7:
            print(recommend_drive_mode(vehicle))

        elif choice == 8:
            trip_km = float(input())
            energy_used_kwh = float(input())

            print(update_trip_record(
                vehicle, trip_km, energy_used_kwh
            ))

        choice = int(input())


def find_lowest_soc(soc_readings):
    lowest = soc_readings[0]
    for value in soc_readings:
        if value < lowest:
            lowest = value
    return lowest


def find_highest_soc(soc_readings):
    highest = soc_readings[0]
    for value in soc_readings:
        if value > highest:
            highest = value
    return highest


def count_critical_soc(soc_readings):
    count = 0
    for value in soc_readings:
        if value < 20:
            count += 1
    return count


def count_normal_soc(soc_readings):
    count = 0
    for value in soc_readings:
        if 20 <= value <= 80:
            count += 1
    return count


def extract_critical_soc(soc_readings):
    critical = []
    for value in soc_readings:
        if value < 20:
            critical.append(value)
    return critical


def count_charging_events(soc_readings):
    count = 0
    for i in range(1, len(soc_readings)):
        if soc_readings[i] > soc_readings[i - 1]:
            count += 1
    return count


# Main program
choice = int(input())

if choice != 0:
    soc_readings = list(map(int, input().replace(",", " ").replace("[", "").replace("]", "").split()))

    # Validate readings
    if any(value < 0 or value > 100 for value in soc_readings):
        print("Invalid SOC. Values must be from 0 to 100.")
    else:
        while choice != 0:

            if choice == 1:
                print(find_lowest_soc(soc_readings))

            elif choice == 2:
                print(find_highest_soc(soc_readings))

            elif choice == 3:
                print(count_critical_soc(soc_readings))

            elif choice == 4:
                print(count_normal_soc(soc_readings))

            elif choice == 5:
                print(extract_critical_soc(soc_readings))

            elif choice == 6:
                print(count_charging_events(soc_readings))

            choice = int(input())

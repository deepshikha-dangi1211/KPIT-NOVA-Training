
import ast

# 1. Validate sensor matrix
def validate_sensor_matrix(sensor_matrix):
    result = []

    for row in sensor_matrix:
        if len(row) == 5 and all(type(x) == int and 0 <= x <= 100 for x in row):
            result.append(row)

    return result


# 2. Calculate frame averages
def calculate_frame_averages(sensor_matrix):
    result = []

    for row in sensor_matrix:
        avg = round(sum(row) / 5, 1)
        result.append(avg)

    return result


# 3. Find critical frames
def find_critical_frames(sensor_matrix, threshold):
    result = []

    for row in sensor_matrix:
        if any(x < threshold for x in row):
            result.append(row)

    return result


# 4. Find weakest sensor
def find_weakest_sensor(sensor_matrix):
    if len(sensor_matrix) == 0:
        return -1

    averages = []

    for col in range(5):
        total = 0
        for row in sensor_matrix:
            total += row[col]

        averages.append(total / len(sensor_matrix))

    weakest = averages.index(min(averages))
    return weakest + 1


# 5. Calibrate scores using lambda
def calibrate_sensor_scores(sensor_matrix, offset):
    result = list(map(
        lambda row: list(map(
            lambda x: max(0, min(100, x + offset)), row
        )),
        sensor_matrix
    ))

    return result


# 6. Sort frames using lambda
def sort_frames_by_reliability(sensor_matrix):
    return sorted(
        sensor_matrix,
        key=lambda row: sum(row) / len(row)
    )


# 7. Transpose sensor matrix
def transpose_sensor_matrix(sensor_matrix):
    if len(sensor_matrix) == 0:
        return []

    result = []

    for col in range(5):
        new_row = []
        for row in sensor_matrix:
            new_row.append(row[col])
        result.append(new_row)

    return result


# 8. Build safety summary
def build_safety_summary(sensor_matrix, threshold):
    result = []

    for i in range(len(sensor_matrix)):
        row = sensor_matrix[i]

        minimum = min(row)
        average = round(sum(row) / 5, 1)

        if minimum >= threshold:
            status = 1
        else:
            status = 0

        result.append([i + 1, minimum, average, status])

    return result


# Main program
choice = int(input())

if choice != 0:
    sensor_matrix = ast.literal_eval(input())

    while choice != 0:

        if choice == 1:
            sensor_matrix = validate_sensor_matrix(sensor_matrix)
            print(sensor_matrix)

        elif choice == 2:
            print(calculate_frame_averages(sensor_matrix))

        elif choice == 3:
            threshold = int(input())
            print(find_critical_frames(sensor_matrix, threshold))

        elif choice == 4:
            print(find_weakest_sensor(sensor_matrix))

        elif choice == 5:
            offset = int(input())
            print(calibrate_sensor_scores(sensor_matrix, offset))

        elif choice == 6:
            print(sort_frames_by_reliability(sensor_matrix))

        elif choice == 7:
            print(transpose_sensor_matrix(sensor_matrix))

        elif choice == 8:
            threshold = int(input())
            print(build_safety_summary(sensor_matrix, threshold))

        choice = int(input())

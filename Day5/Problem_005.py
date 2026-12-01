
# Vehicle Feature Configuration Manager
# Problem ID: Python_FullCodeMarathon_Set1_005

import ast

# Initial feature records
feature_list = [
    {
        "feature_id": 101,
        "feature_name": "LaneKeepAssist",
        "vehicle_model": "XUV700",
        "category": "ADAS",
        "version": "V1.0",
        "usage_count": 120
    },
    {
        "feature_id": 102,
        "feature_name": "AutoParkAssist",
        "vehicle_model": "Harrier",
        "category": "ADAS",
        "version": "V2.1",
        "usage_count": 85
    },
    {
        "feature_id": 103,
        "feature_name": "DriverMonitoring",
        "vehicle_model": "XUV700",
        "category": "Safety",
        "version": "V1.5",
        "usage_count": 150
    }
]

MAX_FEATURES = 20
VALID_CATEGORIES = ["ADAS", "Safety", "Comfort", "Infotainment"]


# 1. Add Feature
def add_feature(feature_list, feature_dict):

    if not isinstance(feature_dict, dict):
        print("Invalid Feature Details")
        return

    required_keys = [
        "feature_id", "feature_name", "vehicle_model",
        "category", "version", "usage_count"
    ]

    if not all(key in feature_dict for key in required_keys):
        print("Invalid Feature Details")
        return

    if len(feature_list) >= MAX_FEATURES:
        print("Maximum Feature Limit Reached")
        return

    for feature in feature_list:
        if feature["feature_id"] == feature_dict["feature_id"]:
            print("Feature Already Exists")
            return

    if feature_dict["category"] not in VALID_CATEGORIES:
        print("Invalid Category")
        return

    if not isinstance(feature_dict["usage_count"], int) or feature_dict["usage_count"] <= 0:
        print("Invalid Usage Count")
        return

    if not isinstance(feature_dict["version"], str) or not feature_dict["version"].startswith("V"):
        print("Invalid Version")
        return

    feature_list.append(feature_dict)
    print("Feature Added Successfully")


# 2. Display Features
def display_features(feature_list):

    if not feature_list:
        print("No Features Available")
        return

    for feature in feature_list:
        print(feature)


# 3. Upgrade Feature Version
def upgrade_feature_version(feature_list, feature_id, version):

    for feature in feature_list:
        if feature["feature_id"] == feature_id:
            feature["version"] = version
            print("Version Updated Successfully")
            return

    print("Feature Not Found")


# 4. Find Features of a Vehicle Model
def find_model_features(feature_list, vehicle_model):

    found = False

    for feature in feature_list:
        if feature["vehicle_model"].lower() == vehicle_model.lower():
            print(feature["feature_name"])
            found = True

    if not found:
        print("Vehicle Model Not Found")


# 5. Calculate Average Usage
def calculate_average_usage(feature_list):

    if not feature_list:
        print("No Features Available")
        return

    total = sum(feature["usage_count"] for feature in feature_list)

    average = total / len(feature_list)

    print(f"Average Usage Count: {average:.2f}")


# 6. Find Least Used Feature
def find_least_used_feature(feature_list):

    if not feature_list:
        print("No Features Available")
        return

    least_feature = min(feature_list, key=lambda x: x["usage_count"])

    print(
        f'{least_feature["feature_name"]}, '
        f'Usage Count: {least_feature["usage_count"]}'
    )


# 7. Group Features by Category
def group_features_by_category(feature_list):

    if not feature_list:
        print("No Features Available")
        return

    category_count = {}

    for feature in feature_list:
        category = feature["category"]

        if category in category_count:
            category_count[category] += 1
        else:
            category_count[category] = 1

    for category, count in category_count.items():
        print(f"{category}: {count}")


# 8. Find Features Above Usage Threshold
def find_features_above_threshold(feature_list, threshold):

    found = False

    for feature in feature_list:
        if feature["usage_count"] > threshold:
            print(feature["feature_name"])
            found = True

    if not found:
        print("No Matching Features Found")


# 9. Count Features per Vehicle Model
def count_features_per_model(feature_list):

    if not feature_list:
        print("No Features Available")
        return

    model_count = {}

    for feature in feature_list:
        model = feature["vehicle_model"]

        if model in model_count:
            model_count[model] += 1
        else:
            model_count[model] = 1

    for model, count in model_count.items():
        print(f"{model}: {count}")


# 10. Generate Deployment Readiness Report
def generate_deployment_readiness_report(feature_list):

    if not feature_list:
        print("No Features Available")
        return

    total_features = len(feature_list)

    total_usage = sum(f["usage_count"] for f in feature_list)

    average_usage = total_usage / total_features

    most_used = max(feature_list, key=lambda x: x["usage_count"])

    least_used = min(feature_list, key=lambda x: x["usage_count"])

    print(f"Total Features: {total_features}")
    print(f"Average Usage Count: {average_usage:.2f}")

    print(f'Most Used Feature: {most_used["feature_name"]}')

    print(f'Least Used Feature: {least_used["feature_name"]}')

    print("Category-wise Feature Count:")
    group_features_by_category(feature_list)

    print("Vehicle Model-wise Feature Count:")
    count_features_per_model(feature_list)


# Main Menu
while True:

    print("\n1. Add Feature")
    print("2. Display Features")
    print("3. Upgrade Feature Version")
    print("4. Find Features of a Vehicle Model")
    print("5. Calculate Average Usage")
    print("6. Find Least Used Feature")
    print("7. Group Features by Category")
    print("8. Find Features Above Usage Threshold")
    print("9. Count Features per Vehicle Model")
    print("10. Generate Deployment Readiness Report")
    print("0. Exit")

    choice = int(input())

    if choice == 1:

        feature_input = ast.literal_eval(input())

        # Convert list input into dictionary
        if isinstance(feature_input, (list, tuple)):
            keys = [
                "feature_id", "feature_name", "vehicle_model",
                "category", "version", "usage_count"
            ]

            feature_dict = dict(zip(keys, feature_input))
        else:
            feature_dict = feature_input

        add_feature(feature_list, feature_dict)

    elif choice == 2:

        display_features(feature_list)

    elif choice == 3:

        feature_id = int(input())
        version = input()

        upgrade_feature_version(feature_list, feature_id, version)

    elif choice == 4:

        vehicle_model = input()

        find_model_features(feature_list, vehicle_model)

    elif choice == 5:

        calculate_average_usage(feature_list)

    elif choice == 6:

        find_least_used_feature(feature_list)

    elif choice == 7:

        group_features_by_category(feature_list)

    elif choice == 8:

        threshold = int(input())

        find_features_above_threshold(feature_list, threshold)

    elif choice == 9:

        count_features_per_model(feature_list)

    elif choice == 10:

        generate_deployment_readiness_report(feature_list)

    elif choice == 0:

        print("Program Terminates Successfully")
        break

    else:

        print("Invalid Menu Choice")

def read_txt(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.readlines()


def validate_and_transform(lines):
    result = []

    for line in lines:
        parts = line.strip().split(",")

        if len(parts) != 3:
            continue

        model, year, cost = parts

        if not year.isdigit() or not cost.isdigit():
            continue

        year = int(year)
        cost = int(cost)

        if year < 2020 or cost <= 0:
            continue

        result.append(f"{model},{year},{cost * 1.10:.2f}")

    return result


data = read_txt("input.txt")
processed = validate_and_transform(data)

with open("output.txt", "w", encoding="utf-8") as file:
    file.write("Model,Year,Updated Cost\n")
    file.write("\n".join(processed))

print("TXT data processed successfully")
print(processed)
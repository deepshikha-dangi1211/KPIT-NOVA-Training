mode = input("Enter vehicle mode (P/R/N/D): ").upper()

match mode:

    case "P":
        print("Parking Mode")

    case "R":
        print("Reverse Mode")

    case "N":
        print("Neutral Mode")

    case "D":
        print("Drive Mode")

    case _:
        print("Invalid Vehicle Mode")
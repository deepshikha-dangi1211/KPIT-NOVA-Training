speed = int(input("Enter vehicle speed: "))

if speed < 0:
    print("Invalid speed")

elif speed <= 30:
    print("Low speed")

elif speed <= 60:
    print("Moderate speed")

elif speed <= 100:
    print("High speed")

else:
    print("Very high speed")
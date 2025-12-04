import sys

if len(sys.argv) > 1:
    script_name = sys.argv[0]
    car = sys.argv[1]
    fuel = int(sys.argv[2])
    mileage = int(sys.argv[3])
else:
    script_name = sys.argv[0]
    car = "SUV"
    fuel = 2
    mileage = 20

range = fuel * mileage

print(f"Car Type = {car}\nFuel in liters = {fuel}\nCar mileage = {mileage}\nRange to Travel = {range}")
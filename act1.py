print("====================================================")
print("               Custom Ride Builder")
print("====================================================")
print("")

print("Here are Your choices")
print("1. Bike")
print("2. Car")
print("")

choice=int(input("Write either 1 or 2:  "))
print("")

if choice==1:
    print("1. Scooter")
    print("2. Mountain Bike")
    print("")
    bike_type=int(input("Choose between either 1 or 2:  "))
    if bike_type==1:
        print("Your picked Scooter")
        print("Top speed: 80 mph")
        print("Great for the roadways")
    elif bike_type==2:
        print("You picked Mountain Bike")
        print("Top speed: 120mph")
        print("Great for the mountains and off road")
    else:
        print("Not Valid Input")

elif choice==2:
    print("1. Sedan")
    print("2. SUV")
    print("")
    car_type=int(input("Choose Between either 1 or 2"))
    if car_type==1:
        print("You picked Sedan")
        print("Top Speed: 100 mph")
        print("Great for small families")
    elif car_type==2:
        print("You picked SUV")
        print("Top Speed: 170 mph")
        print("Your family better be ready for some off road")
    else:
        print("Not valid input")

else:
    print("Not Valid input")

print("====================================================")
print("       Thanks for using Custom ride builder")
print("====================================================")

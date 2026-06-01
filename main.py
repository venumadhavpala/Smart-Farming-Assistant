from database.crops import crops

print("Available Crops:")
print("1. Tomato")
print("2. Groundnut")

choice = input("\nSelect Crop: ")

if choice == "1":
    print("\nTomato Information")
    print("Soil:", crops["tomato"]["soil"])
    print("Watering:", crops["tomato"]["watering"])
    print("Harvest:", crops["tomato"]["harvest"])

elif choice == "2":
    print("\nGroundnut Information")
    print("Soil:", crops["groundnut"]["soil"])
    print("Watering:", crops["groundnut"]["watering"])
    print("Harvest:", crops["groundnut"]["harvest"])

else:
    print("Invalid Choice")
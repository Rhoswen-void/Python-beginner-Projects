from Car_inventory import *

# Create car instances
car1 = Car_inv("Mustang GT", "Red", 2022, "Ford", 35000, 250, "V6")
car2 = Car_inv("Civic Type R", "Blue", 2023, "Honda", 44000, 272, "V4")
car3 = Car_inv("Challenger Hellcat", "Black", 2021, "Dodge", 65000, 327, "V8")
car4 = Car_inv("Camaro LT", "Yellow", 2020, "Chevrolet", 28000, 240, "V6")
car5 = Car_inv("911 GT3", "Silver", 2024, "Porsche", 180000, 318, "Flat-6")

# Put them into an inventory list
inventory = [car1, car2, car3, car4, car5]

for car in inventory:
    print(car)
print("\n")
Car_inv.inv_cost()
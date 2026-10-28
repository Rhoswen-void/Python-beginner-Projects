class Car_inv:
    count = 0
    tot_cost = 0

    def __init__(self, model, color, year, brand, cost, speed, engine):
        self.model = model
        self.color = color
        self.year = year
        self.brand = brand
        self._cost = cost
        self._speed = speed
        self.engine = engine
        
        # 1. Properly update class variables
        Car_inv.count += 1
        Car_inv.tot_cost += cost

    def get_info(self):
        print(f"Model of the Car: {self.model}")
        print(f"Color: {self.color}")
        print(f"Brand: {self.brand}")
        print(f"Cost: {self.cost}")

    @classmethod
    def inv_cost(cls):
        # 2. Corrected attribute reference
        print(f"The total cost of the car inventory is: ${cls.tot_cost}")

    @classmethod
    def no_cars(cls):
        print(f"There are {cls.count} cars in my car inventory.")

    @property
    def speed(self):
        return f"{self._speed} km/h"

    @property
    def cost(self):
        return f"$ {self._cost}"

    # 3. Decorator method set as static or helper function
    @staticmethod
    def mod_engine(func):
        def wrapper(self, *args, **kwargs):
            if self.engine == "V6":
                print("Your engine was upgraded to V12!!")
                self.engine = "V12"
            else:
                print(f"Cannot mod the {self.engine} engine as it is not a V6 engine.")
            return func(self, *args, **kwargs)
        return wrapper

    @mod_engine
    def disp_engine(self):
        print(f"You have a {self.engine} engine")

    def __str__(self):
        return f"I have {self.color} color {self.model}, manufactured by {self.brand} in {self.year}."

    def __lt__(self, other):
        return self.cost < other.cost
# Base class: Device
class Device:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.__battery_life = battery_life  # Encapsulated attribute (private)

    def show_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Battery: {self.__battery_life}%")

    # Getter for encapsulated attribute
    def get_battery_life(self):
        return self.__battery_life

    # Setter for encapsulated attribute
    def charge(self, amount):
        self.__battery_life = min(100, self.__battery_life + amount)
        print(f"Charging... Battery is now {self.__battery_life}%")
# Polymorphism Challenge: Vehicles
class Vehicle:
    def move(self):
        pass  # Placeholder for polymorphism

class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing on water ⛵")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()

# Derived class: Smartphone
class Smartphone(Device):
    def __init__(self, brand, model, battery_life, camera_megapixels, storage_gb):
        super().__init__(brand, model, battery_life)  # Call base class constructor
        self.camera_megapixels = camera_megapixels
        self.storage_gb = storage_gb

    def take_photo(self):
        print(f"Taking a photo with {self.camera_megapixels}MP camera!")

    def show_info(self):
        super().show_info()
        print(f"Camera: {self.camera_megapixels}MP, Storage: {self.storage_gb}GB")

# Example usage
my_phone = Smartphone("Samsung", "Galaxy S25", 80, 108, 512)
my_phone.show_info()
my_phone.take_photo()
my_phone.charge(15)

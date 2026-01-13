"""
OBJECT-ORIENTED PROGRAMMING (OOP) IN PYTHON
============================================
OOP is a programming paradigm using objects and classes.
"""

# ========== CLASSES AND OBJECTS ==========
print("=" * 60)
print("1. CLASSES AND OBJECTS")
print("=" * 60)

# Define a class
class Dog:
    """A class representing a dog."""
    
    # Constructor - runs when object is created
    def __init__(self, name, breed, age):
        self.name = name      # Instance attribute
        self.breed = breed
        self.age = age
    
    # Method
    def bark(self):
        return f"{self.name} says: Woof!"
    
    def get_info(self):
        return f"{self.name} is a {self.breed}, {self.age} years old"

# Create objects (instances)
dog1 = Dog("Buddy", "Golden Retriever", 3)
dog2 = Dog("Max", "German Shepherd", 5)

print(dog1.get_info())
print(dog1.bark())
print(dog2.get_info())
print(dog2.bark())

# ========== CLASS ATTRIBUTES ==========
print("\n" + "=" * 60)
print("2. CLASS ATTRIBUTES vs INSTANCE ATTRIBUTES")
print("=" * 60)

class Animal:
    species = "Unknown"  # Class attribute (shared by all instances)
    
    def __init__(self, name):
        self.name = name  # Instance attribute (unique to each instance)

# Class attribute
print(f"Animal.species: {Animal.species}")

# Instance attributes
lion = Animal("Simba")
tiger = Animal("Shere Khan")

print(f"lion.name: {lion.name}")
print(f"tiger.name: {tiger.name}")
print(f"Both access species: {lion.species}, {tiger.species}")

# ========== METHODS ==========
print("\n" + "=" * 60)
print("3. TYPES OF METHODS")
print("=" * 60)

class Car:
    total_cars = 0  # Class attribute
    
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        Car.total_cars += 1
    
    # Instance method
    def get_info(self):
        return f"{self.brand} {self.model}"
    
    # Class method
    @classmethod
    def get_total_cars(cls):
        return f"Total cars: {cls.total_cars}"
    
    # Static method
    @staticmethod
    def is_valid_brand(brand):
        valid_brands = ["Toyota", "Honda", "BMW", "Ferrari"]
        return brand in valid_brands

# Instance method
car1 = Car("Toyota", "Camry")
print(car1.get_info())

car2 = Car("Honda", "Civic")
print(car2.get_info())

# Class method
print(Car.get_total_cars())

# Static method
print(Car.is_valid_brand("Toyota"))
print(Car.is_valid_brand("Tesla"))

# ========== ENCAPSULATION ==========
print("\n" + "=" * 60)
print("4. ENCAPSULATION - Private attributes")
print("=" * 60)

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private attribute (starts with __)
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited ${amount}"
        return "Invalid amount"
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return f"Withdrew ${amount}"
        return "Insufficient funds"
    
    def get_balance(self):  # Getter
        return self.__balance

account = BankAccount("John", 1000)
print(account.deposit(500))
print(account.withdraw(200))
print(f"Balance: ${account.get_balance()}")

# Try to access private attribute (will fail or name-mangle)
try:
    print(account.__balance)
except AttributeError:
    print("Cannot access private attribute directly")

# ========== INHERITANCE ==========
print("\n" + "=" * 60)
print("5. INHERITANCE - Create class hierarchy")
print("=" * 60)

# Parent class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def display_info(self):
        return f"{self.brand} {self.model}"

# Child class
class Bike(Vehicle):
    def __init__(self, brand, model, bike_type):
        super().__init__(brand, model)  # Call parent constructor
        self.bike_type = bike_type
    
    def display_info(self):  # Override parent method
        parent_info = super().display_info()
        return f"{parent_info} ({self.bike_type})"

# Another child class
class Truck(Vehicle):
    def __init__(self, brand, model, payload):
        super().__init__(brand, model)
        self.payload = payload
    
    def display_info(self):
        return f"{self.brand} {self.model} - Payload: {self.payload} tons"

bike = Bike("Harley", "Street 750", "Cruiser")
print(f"Bike: {bike.display_info()}")

truck = Truck("Volvo", "FH16", 25)
print(f"Truck: {truck.display_info()}")

# ========== POLYMORPHISM ==========
print("\n" + "=" * 60)
print("6. POLYMORPHISM - Same interface, different behavior")
print("=" * 60)

class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        import math
        return math.pi * self.radius ** 2

shapes = [
    Rectangle(5, 4),
    Circle(3),
    Rectangle(10, 2)
]

print("Shape areas:")
for shape in shapes:
    print(f"  Area: {shape.area():.2f}")

# ========== OPERATOR OVERLOADING ==========
print("\n" + "=" * 60)
print("7. OPERATOR OVERLOADING - Custom operators")
print("=" * 60)

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    # Addition
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    # Subtraction
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    
    # String representation
    def __str__(self):
        return f"({self.x}, {self.y})"
    
    # Comparison
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

v1 = Vector(1, 2)
v2 = Vector(3, 4)

print(f"v1: {v1}")
print(f"v2: {v2}")
print(f"v1 + v2: {v1 + v2}")
print(f"v2 - v1: {v2 - v1}")
print(f"v1 == v2: {v1 == v2}")

# ========== SPECIAL METHODS ==========
print("\n" + "=" * 60)
print("8. SPECIAL METHODS (Dunder methods)")
print("=" * 60)

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    def __len__(self):
        return self.pages
    
    def __lt__(self, other):
        return self.pages < other.pages

book1 = Book("Python 101", "Guido", 450)
book2 = Book("Advanced Python", "Raymond", 600)

print(f"str(): {str(book1)}")
print(f"repr(): {repr(book1)}")
print(f"len(): {len(book1)} pages")
print(f"book1 < book2: {book1 < book2}")

# ========== ABSTRACT CLASSES ==========
print("\n" + "=" * 60)
print("9. ABSTRACT CLASSES")
print("=" * 60)

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass
    
    def describe(self):
        return "This is an animal"

class Cat(Animal):
    def make_sound(self):
        return "Meow"

class Dog(Animal):
    def make_sound(self):
        return "Woof"

# Cannot instantiate abstract class
# animal = Animal()  # Error!

# But can instantiate concrete subclasses
cat = Cat()
dog = Dog()

print(cat.make_sound())
print(dog.make_sound())
print(cat.describe())

# ========== MULTIPLE INHERITANCE ==========
print("\n" + "=" * 60)
print("10. MULTIPLE INHERITANCE")
print("=" * 60)

class Swimmer:
    def swim(self):
        return "Swimming"

class Flyer:
    def fly(self):
        return "Flying"

class Duck(Swimmer, Flyer):
    pass

duck = Duck()
print(f"Duck: {duck.swim()}, {duck.fly()}")

# ========== COMPOSITION ==========
print("\n" + "=" * 60)
print("11. COMPOSITION - Has-a relationship")
print("=" * 60)

class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
    
    def start(self):
        return "Engine started"

class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine  # Composition
    
    def drive(self):
        return f"{self.brand} with {self.engine.horsepower}hp engine"

engine = Engine(150)
car = Car("BMW", engine)
print(car.drive())
print(car.engine.start())

# ========== PRACTICAL EXAMPLE ==========
print("\n" + "=" * 60)
print("12. PRACTICAL EXAMPLE - E-commerce system")
print("=" * 60)

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def total_value(self):
        return self.price * self.quantity
    
    def __str__(self):
        return f"{self.name} - ${self.price} x {self.quantity}"

class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add_item(self, product):
        self.items.append(product)
    
    def total_cost(self):
        return sum(item.total_value() for item in self.items)
    
    def display(self):
        for item in self.items:
            print(f"  {item}")

# Usage
cart = ShoppingCart()
cart.add_item(Product("Laptop", 1000, 1))
cart.add_item(Product("Mouse", 25, 2))
cart.add_item(Product("Keyboard", 75, 1))

print("Shopping Cart:")
cart.display()
print(f"Total: ${cart.total_cost()}")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY - OOP CONCEPTS")
print("=" * 60)
print("""
Concept             | Description
--------------------|-------------------------------------------
Class               | Blueprint for objects
Object              | Instance of a class
Attribute           | Data associated with object
Method              | Function associated with object
Constructor (__init)| Initializes object
Encapsulation       | Hide internal implementation
Inheritance         | Create class hierarchy
Polymorphism        | Same interface, different behavior
Abstraction         | Hide complexity, show essentials
Composition         | Has-a relationship
""")

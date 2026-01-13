"""
FUNCTIONS IN PYTHON
====================
Functions are reusable blocks of code that perform specific tasks.
"""

# ========== BASIC FUNCTIONS ==========
print("=" * 60)
print("1. BASIC FUNCTIONS - Define and call")
print("=" * 60)

# Simple function with no parameters
def greet():
    print("Hello, World!")

greet()

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# Function with return value
def add(a, b):
    result = a + b
    return result

sum_result = add(5, 3)
print(f"5 + 3 = {sum_result}")

# ========== PARAMETERS AND ARGUMENTS ==========
print("\n" + "=" * 60)
print("2. PARAMETERS AND ARGUMENTS")
print("=" * 60)

# Multiple parameters
def calculate_area(length, width):
    area = length * width
    return area

area = calculate_area(10, 5)
print(f"Area of 10x5 rectangle: {area}")

# Parameters with different data types
def describe_person(name, age, city):
    return f"{name} is {age} years old and lives in {city}"

info = describe_person("John", 30, "New York")
print(info)

# ========== DEFAULT PARAMETERS ==========
print("\n" + "=" * 60)
print("3. DEFAULT PARAMETERS")
print("=" * 60)

# Function with default values
def power(base, exponent=2):
    return base ** exponent

print(f"3^2 = {power(3)}")          # Uses default exponent=2
print(f"3^3 = {power(3, 3)}")       # Overrides default
print(f"2^4 = {power(2, 4)}")

# Multiple defaults
def create_profile(name, age=25, city="Unknown"):
    return f"{name}, {age} years old, from {city}"

print(create_profile("Alice"))
print(create_profile("Bob", 30))
print(create_profile("Charlie", 28, "London"))

# ========== KEYWORD ARGUMENTS ==========
print("\n" + "=" * 60)
print("4. KEYWORD ARGUMENTS")
print("=" * 60)

def book_flight(name, destination, date, seat_class="Economy"):
    return f"Booked {seat_class} ticket for {name} to {destination} on {date}"

# Positional arguments
print(book_flight("Alice", "Paris", "2024-06-01"))

# Mixed positional and keyword
print(book_flight("Bob", "Tokyo", "2024-07-15", "Business"))

# All keyword arguments
print(book_flight(seat_class="First", name="Charlie", destination="Dubai", date="2024-08-01"))

# ========== *ARGS - VARIABLE POSITIONAL ARGUMENTS ==========
print("\n" + "=" * 60)
print("5. *ARGS - Variable number of positional arguments")
print("=" * 60)

# Function accepts any number of arguments
def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(f"sum(5, 10): {sum_numbers(5, 10)}")
print(f"sum(1, 2, 3, 4, 5): {sum_numbers(1, 2, 3, 4, 5)}")

# Print function details
def print_values(*args):
    print(f"You passed {len(args)} values:")
    for i, val in enumerate(args):
        print(f"  Arg {i}: {val}")

print_values("hello", 42, 3.14, True)

# ========== **KWARGS - VARIABLE KEYWORD ARGUMENTS ==========
print("\n" + "=" * 60)
print("6. **KWARGS - Variable number of keyword arguments")
print("=" * 60)

# Function accepts any number of keyword arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print("Print info with keywords:")
print_info(name="Alice", age=25, city="New York")

# Building a dictionary
def create_config(**kwargs):
    config = {}
    for key, value in kwargs.items():
        config[key] = value
    return config

settings = create_config(host="localhost", port=8000, debug=True)
print(f"\nConfig: {settings}")

# ========== COMBINING *ARGS AND **KWARGS ==========
print("\n" + "=" * 60)
print("7. COMBINING *ARGS AND **KWARGS")
print("=" * 60)

def flexible_function(name, *args, **kwargs):
    print(f"Name: {name}")
    print(f"Additional args: {args}")
    print(f"Keyword args: {kwargs}")

flexible_function("Alice", 1, 2, 3, color="red", size="large")

# ========== UNPACKING ARGUMENTS ==========
print("\n" + "=" * 60)
print("8. UNPACKING ARGUMENTS")
print("=" * 60)

def greet_three(a, b, c):
    print(f"Hello {a}, {b}, {c}!")

# Unpack list
names = ["Alice", "Bob", "Charlie"]
greet_three(*names)

# Unpack dictionary
def info(name, age, city):
    print(f"{name} is {age} and lives in {city}")

person_data = {"name": "John", "age": 30, "city": "London"}
info(**person_data)

# ========== RETURN VALUES ==========
print("\n" + "=" * 60)
print("9. RETURN VALUES")
print("=" * 60)

# Single return
def square(x):
    return x ** 2

print(f"Square of 5: {square(5)}")

# Multiple return values (returns tuple)
def get_min_max(numbers):
    return min(numbers), max(numbers)

numbers = [3, 1, 4, 1, 5, 9, 2, 6]
minimum, maximum = get_min_max(numbers)
print(f"Min: {minimum}, Max: {maximum}")

# No explicit return (returns None)
def no_return():
    x = 5
    # No return statement

result = no_return()
print(f"Result of no_return(): {result}")

# ========== DOCSTRINGS ==========
print("\n" + "=" * 60)
print("10. DOCSTRINGS - Documentation")
print("=" * 60)

def divide(a, b):
    """
    Divide two numbers.
    
    Parameters:
        a: The dividend
        b: The divisor (must not be zero)
    
    Returns:
        The result of a / b
    
    Raises:
        ZeroDivisionError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# Access docstring
print(divide.__doc__)

# ========== LAMBDA FUNCTIONS ==========
print("\n" + "=" * 60)
print("11. LAMBDA FUNCTIONS - Anonymous functions")
print("=" * 60)

# Simple lambda
square_lambda = lambda x: x ** 2
print(f"Square 5: {square_lambda(5)}")

# Lambda with multiple arguments
add_lambda = lambda x, y: x + y
print(f"Add 3 + 4: {add_lambda(3, 4)}")

# Lambda with map
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(f"Squared: {squared}")

# Lambda with filter
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")

# Lambda with sorted
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
sorted_by_score = sorted(students, key=lambda x: x[1], reverse=True)
print(f"Sorted by score: {sorted_by_score}")

# ========== SCOPE AND GLOBAL ==========
print("\n" + "=" * 60)
print("12. VARIABLE SCOPE")
print("=" * 60)

global_var = "I'm global"

def demonstrate_scope():
    local_var = "I'm local"
    print(f"Inside function: {global_var}")
    print(f"Inside function: {local_var}")

demonstrate_scope()
print(f"Outside function: {global_var}")

# Accessing global variable
counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
print(f"Counter: {counter}")

# ========== PRACTICAL EXAMPLES ==========
print("\n" + "=" * 60)
print("13. PRACTICAL EXAMPLES")
print("=" * 60)

# Example 1: Temperature conversion
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

print(f"0°C = {celsius_to_fahrenheit(0)}°F")
print(f"32°F = {fahrenheit_to_celsius(32)}°C")

# Example 2: List operations
def remove_duplicates(items):
    return list(dict.fromkeys(items))

data = [1, 2, 2, 3, 3, 3, 4]
print(f"Remove duplicates from {data}: {remove_duplicates(data)}")

# Example 3: Password validator
def is_valid_password(password):
    if len(password) < 8:
        return False
    if not any(c.isupper() for c in password):
        return False
    if not any(c.isdigit() for c in password):
        return False
    return True

print(f"'Pass123': {is_valid_password('Pass123')}")
print(f"'weak': {is_valid_password('weak')}")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY - FUNCTION FEATURES")
print("=" * 60)
print("""
Feature                 | Example
------------------------|------------------------------------------
Basic function          | def func(): ...
Parameters              | def func(a, b): ...
Default parameters      | def func(a=1): ...
Keyword arguments       | func(a=1, b=2)
*args                   | def func(*args): ...
**kwargs                | def func(**kwargs): ...
Return value            | return result
Multiple returns        | return a, b
Docstring               | \"\"\"Documentation\"\"\"
Lambda function         | lambda x: x ** 2
""")

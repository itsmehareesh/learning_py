"""
VARIABLES AND DATA TYPES IN PYTHON
==================================
Variables are containers for storing data values.
Python has various built-in data types: int, float, str, bool, list, dict, tuple, set
"""

# ========== VARIABLES ==========
print("=" * 50)
print("1. VARIABLES - Creating and naming variables")
print("=" * 50)

# Variable assignment (Python is dynamically typed)
name = "John"
age = 25
height = 5.9
is_student = True

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
print(f"Is Student: {is_student}")

# Multiple assignment
a, b, c = 1, 2, 3
print(f"Multiple assignment: a={a}, b={b}, c={c}")

# Swapping variables
x, y = 10, 20
print(f"Before swap: x={x}, y={y}")
x, y = y, x
print(f"After swap: x={x}, y={y}")

# ========== INT (INTEGER) ==========
print("\n" + "=" * 50)
print("2. INT - Whole numbers")
print("=" * 50)

num1 = 10
num2 = -5
num3 = 0

print(f"Positive integer: {num1}")
print(f"Negative integer: {num2}")
print(f"Zero: {num3}")

# Type checking
print(f"Type of num1: {type(num1)}")

# Integer operations
print(f"Addition: 10 + 5 = {10 + 5}")
print(f"Subtraction: 10 - 5 = {10 - 5}")
print(f"Multiplication: 10 * 5 = {10 * 5}")
print(f"Division: 10 / 5 = {10 / 5}")  # Returns float
print(f"Floor Division: 10 // 3 = {10 // 3}")  # Returns int
print(f"Modulus (remainder): 10 % 3 = {10 % 3}")
print(f"Power: 2 ** 3 = {2 ** 3}")

# ========== FLOAT (DECIMAL) ==========
print("\n" + "=" * 50)
print("3. FLOAT - Decimal numbers")
print("=" * 50)

price = 19.99
temperature = -3.5
pi = 3.14159

print(f"Price: {price}")
print(f"Temperature: {temperature}")
print(f"Pi: {pi}")
print(f"Type of price: {type(price)}")

# Float operations
print(f"Float addition: {5.5 + 2.3}")
print(f"Float division: {10.0 / 3}")
print(f"Rounding: {round(3.14159, 2)}")

# ========== STRING (TEXT) ==========
print("\n" + "=" * 50)
print("4. STRING - Text data")
print("=" * 50)

message = "Hello, Python!"
single_quote = 'Single quotes work too'
multi_line = """This is a
multi-line
string"""

print(f"Message: {message}")
print(f"Single quote: {single_quote}")
print(f"Multi-line:\n{multi_line}")
print(f"Type of message: {type(message)}")

# String indexing
text = "Python"
print(f"\nString indexing of '{text}':")
print(f"First character [0]: {text[0]}")
print(f"Last character [-1]: {text[-1]}")
print(f"Characters [0:3]: {text[0:3]}")

# String methods
print(f"\nString methods:")
print(f"Uppercase: {message.upper()}")
print(f"Lowercase: {message.lower()}")
print(f"Length: {len(message)}")
print(f"Replace: {message.replace('Python', 'Programming')}")
print(f"Split: {message.split(',')}")
print(f"Stripped: '  spaces  '.strip() = '{'  spaces  '.strip()}'")

# String concatenation
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(f"Concatenation: {full_name}")

# String formatting
print(f"F-string: Hello {first_name}!")
print("Format method: Hello {}!".format(first_name))
print("Old style: Hello %s!" % first_name)

# ========== BOOLEAN ==========
print("\n" + "=" * 50)
print("5. BOOLEAN - True or False")
print("=" * 50)

is_valid = True
is_empty = False

print(f"is_valid: {is_valid}, Type: {type(is_valid)}")
print(f"is_empty: {is_empty}, Type: {type(is_empty)}")

# Boolean operations
print(f"\nBoolean operations:")
print(f"True and False = {True and False}")
print(f"True or False = {True or False}")
print(f"not True = {not True}")

# Comparison operations return booleans
print(f"\nComparison results:")
print(f"10 > 5: {10 > 5}")
print(f"10 == 10: {10 == 10}")
print(f"10 != 5: {10 != 5}")
print(f"'hello' == 'hello': {'hello' == 'hello'}")

# ========== TYPE CONVERSION ==========
print("\n" + "=" * 50)
print("6. TYPE CONVERSION - Converting between types")
print("=" * 50)

# String to int
str_num = "42"
converted_int = int(str_num)
print(f"String to int: '{str_num}' -> {converted_int} (type: {type(converted_int)})")

# String to float
str_float = "3.14"
converted_float = float(str_float)
print(f"String to float: '{str_float}' -> {converted_float} (type: {type(converted_float)})")

# Int to string
num = 100
converted_str = str(num)
print(f"Int to string: {num} -> '{converted_str}' (type: {type(converted_str)})")

# Float to int
flt = 3.99
converted_int_from_float = int(flt)
print(f"Float to int: {flt} -> {converted_int_from_float} (loses decimal)")

# String to boolean
print(f"bool('hello'): {bool('hello')}")  # True - non-empty string
print(f"bool(''): {bool('')}")  # False - empty string
print(f"bool(0): {bool(0)}")  # False
print(f"bool(1): {bool(1)}")  # True

# ========== CONSTANTS ==========
print("\n" + "=" * 50)
print("7. CONSTANTS - Variables that shouldn't change")
print("=" * 50)

# By convention, constants are written in UPPERCASE
PI = 3.14159
GRAVITY = 9.8
MAX_USERS = 100

print(f"PI = {PI}")
print(f"GRAVITY = {GRAVITY}")
print(f"MAX_USERS = {MAX_USERS}")
print("Note: These are just conventions. Python doesn't enforce immutability.")

# ========== SUMMARY ==========
print("\n" + "=" * 50)
print("SUMMARY TABLE")
print("=" * 50)
print("""
Type        | Example           | Use Case
------------|-------------------|-----------
int         | 42, -10, 0        | Whole numbers
float       | 3.14, -2.5        | Decimal numbers
str         | "hello"           | Text data
bool        | True, False       | Logic/conditions
list        | [1, 2, 3]         | Ordered collection
tuple       | (1, 2, 3)         | Immutable collection
dict        | {"a": 1}          | Key-value pairs
set         | {1, 2, 3}         | Unique values
""")

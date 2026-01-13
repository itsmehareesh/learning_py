"""
TUPLES IN PYTHON
================
Tuples are ordered, immutable (unchangeable) collections.
Once created, they cannot be modified.
"""

# ========== CREATING TUPLES ==========
print("=" * 60)
print("1. CREATING TUPLES")
print("=" * 60)

# Empty tuple
empty_tuple = ()
print(f"Empty tuple: {empty_tuple}")

# Tuple with one element (comma is required)
single_element = (42,)
print(f"Single element tuple: {single_element}")

# Without parentheses (still a tuple)
single_no_paren = 42,
print(f"Tuple without parentheses: {single_no_paren}")

# Multiple elements
numbers = (1, 2, 3, 4, 5)
print(f"Numbers tuple: {numbers}")

# Mixed types
mixed = (1, "hello", 3.14, True, None)
print(f"Mixed types: {mixed}")

# Using tuple() constructor
tuple_from_list = tuple([1, 2, 3])
print(f"From list using tuple(): {tuple_from_list}")

# Nested tuples
nested = ((1, 2), (3, 4), (5, 6))
print(f"Nested tuples: {nested}")

# ========== ACCESSING ELEMENTS ==========
print("\n" + "=" * 60)
print("2. ACCESSING ELEMENTS")
print("=" * 60)

colors = ("red", "green", "blue", "yellow", "purple")
print(f"Tuple: {colors}")

# Positive indexing
print(f"\nPositive indexing:")
print(f"colors[0]: {colors[0]}")
print(f"colors[2]: {colors[2]}")
print(f"colors[4]: {colors[4]}")

# Negative indexing
print(f"\nNegative indexing:")
print(f"colors[-1]: {colors[-1]}")
print(f"colors[-2]: {colors[-2]}")

# ========== SLICING ==========
print("\n" + "=" * 60)
print("3. SLICING")
print("=" * 60)

print(f"Tuple: {colors}")
print(f"colors[0:3]:    {colors[0:3]}")
print(f"colors[1:4]:    {colors[1:4]}")
print(f"colors[::2]:    {colors[::2]}")
print(f"colors[::-1]:   {colors[::-1]}")

# ========== TUPLE PROPERTIES ==========
print("\n" + "=" * 60)
print("4. TUPLE PROPERTIES - Immutability")
print("=" * 60)

my_tuple = (1, 2, 3)
print(f"Original tuple: {my_tuple}")

# Trying to modify will raise an error
try:
    my_tuple[0] = 99
except TypeError as e:
    print(f"Error when trying to modify: {e}")

# ========== TUPLE METHODS ==========
print("\n" + "=" * 60)
print("5. TUPLE METHODS")
print("=" * 60)

# Count
numbers_tuple = (1, 2, 2, 3, 2, 4, 4, 4)
print(f"Tuple: {numbers_tuple}")
print(f"count(2): {numbers_tuple.count(2)}")
print(f"count(4): {numbers_tuple.count(4)}")

# Index
print(f"index(3): {numbers_tuple.index(3)}")
print(f"index(2): {numbers_tuple.index(2)}")  # First occurrence

# ========== UNPACKING TUPLES ==========
print("\n" + "=" * 60)
print("6. UNPACKING TUPLES")
print("=" * 60)

# Basic unpacking
coordinates = (10, 20)
x, y = coordinates
print(f"Coordinates tuple: {coordinates}")
print(f"After unpacking: x={x}, y={y}")

# Unpacking with multiple values
person = ("John", 25, "Engineer")
name, age, job = person
print(f"\nPerson: {person}")
print(f"Name: {name}, Age: {age}, Job: {job}")

# Unpacking with *
a, *middle, b = (1, 2, 3, 4, 5)
print(f"\nUnpacking (1, 2, 3, 4, 5) with a, *middle, b:")
print(f"a={a}, middle={middle}, b={b}")

# Unpacking with _
data = (100, 200, 300)
first, _, third = data
print(f"\nTuple: {data}")
print(f"Unpacking with _: first={first}, third={third}")

# ========== TUPLE OPERATIONS ==========
print("\n" + "=" * 60)
print("7. TUPLE OPERATIONS")
print("=" * 60)

t1 = (1, 2, 3)
t2 = (4, 5, 6)

# Concatenation
combined = t1 + t2
print(f"{t1} + {t2} = {combined}")

# Repetition
repeated = (1, 2) * 3
print(f"(1, 2) * 3 = {repeated}")

# Length
print(f"len({combined}): {len(combined)}")

# Min, Max, Sum
numbers = (3, 1, 4, 1, 5, 9)
print(f"\nTuple: {numbers}")
print(f"min(): {min(numbers)}")
print(f"max(): {max(numbers)}")
print(f"sum(): {sum(numbers)}")

# Membership
print(f"5 in {numbers}: {5 in numbers}")
print(f"10 in {numbers}: {10 in numbers}")

# ========== ITERATION ==========
print("\n" + "=" * 60)
print("8. ITERATING THROUGH TUPLES")
print("=" * 60)

items = ("apple", "banana", "cherry")

print("Simple loop:")
for item in items:
    print(f"  {item}")

print("\nWith enumerate():")
for index, item in enumerate(items):
    print(f"  {index}: {item}")

# ========== TUPLES VS LISTS ==========
print("\n" + "=" * 60)
print("9. TUPLES VS LISTS")
print("=" * 60)

print("""
Feature         | List              | Tuple
----------------|-------------------|------------------
Mutable         | Yes (changeable)  | No (fixed)
Speed           | Slower            | Faster
Syntax          | [1, 2, 3]         | (1, 2, 3)
Methods         | Many (append...)  | Few (count, index)
Memory          | More              | Less
Use Case        | Dynamic data      | Fixed collections
Safe for dict   | No (keys)         | Yes (hashable)
""")

# ========== NAMED TUPLES ==========
print("\n" + "=" * 60)
print("10. NAMED TUPLES (Advanced)")
print("=" * 60)

from collections import namedtuple

# Define a named tuple
Point = namedtuple('Point', ['x', 'y'])
p = Point(3, 4)

print(f"Named tuple Point: {p}")
print(f"Access by name: p.x={p.x}, p.y={p.y}")
print(f"Access by index: p[0]={p[0]}, p[1]={p[1]}")

# Another example
Person = namedtuple('Person', ['name', 'age', 'city'])
john = Person("John", 25, "New York")
print(f"\nPerson: {john}")
print(f"Name: {john.name}, Age: {john.age}, City: {john.city}")

# ========== PRACTICAL EXAMPLES ==========
print("\n" + "=" * 60)
print("11. PRACTICAL EXAMPLES")
print("=" * 60)

# Function returning multiple values
def get_coordinates():
    return (10, 20)

coords = get_coordinates()
x, y = coords
print(f"Function returns tuple: {coords}")
print(f"Unpacked: x={x}, y={y}")

# Dictionary with tuple keys
locations = {
    (0, 0): "Origin",
    (1, 1): "Diagonal",
    (5, 5): "Point"
}
print(f"\nDictionary with tuple keys: {locations}")
print(f"locations[(1, 1)]: {locations[(1, 1)]}")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("""
Tuples are immutable sequences useful for:
- Fixed data that shouldn't change
- Using as dictionary keys
- Returning multiple values from functions
- Slightly better performance than lists
- Ensuring data integrity

Key differences from lists:
- Cannot be modified (immutable)
- Faster and use less memory
- Can be used as dictionary keys
- Limited methods (only count and index)
""")

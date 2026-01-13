"""
DICTIONARIES IN PYTHON
======================
Dictionaries are unordered collections of key-value pairs.
Each key maps to a value.
"""

# ========== CREATING DICTIONARIES ==========
print("=" * 60)
print("1. CREATING DICTIONARIES")
print("=" * 60)

# Empty dictionary
empty_dict = {}
empty_dict2 = dict()
print(f"Empty dict: {empty_dict}")

# Dictionary with key-value pairs
student = {"name": "John", "age": 20, "grade": "A"}
print(f"Student: {student}")

# Mixed value types
info = {
    "name": "Alice",
    "age": 25,
    "height": 5.9,
    "is_student": True,
    "hobbies": ["reading", "gaming"],
    "contact": {"email": "alice@example.com", "phone": "123-456"}
}
print(f"Mixed types: {info}")

# Using dict() constructor
dict_from_pairs = dict([("a", 1), ("b", 2), ("c", 3)])
print(f"From tuples: {dict_from_pairs}")

# Using fromkeys()
default_dict = dict.fromkeys(["name", "age", "city"], "Unknown")
print(f"Using fromkeys(): {default_dict}")

# ========== ACCESSING VALUES ==========
print("\n" + "=" * 60)
print("2. ACCESSING VALUES")
print("=" * 60)

person = {"name": "Bob", "age": 30, "city": "New York"}
print(f"Dictionary: {person}")

# Using bracket notation
print(f"\nBracket notation:")
print(f"person['name']: {person['name']}")
print(f"person['age']: {person['age']}")

# Using get() method (safer, won't raise error)
print(f"\nUsing get():")
print(f"person.get('name'): {person.get('name')}")
print(f"person.get('country'): {person.get('country')}")  # Returns None
print(f"person.get('country', 'USA'): {person.get('country', 'USA')}")  # Default value

# Accessing keys
print(f"\nKeys: {person.keys()}")
print(f"Values: {person.values()}")
print(f"Items: {person.items()}")

# ========== MODIFYING DICTIONARIES ==========
print("\n" + "=" * 60)
print("3. MODIFYING DICTIONARIES")
print("=" * 60)

employee = {"name": "Charlie", "position": "Developer"}
print(f"Original: {employee}")

# Updating values
employee["name"] = "Charles"
print(f"After updating name: {employee}")

# Adding new key-value pairs
employee["salary"] = 75000
print(f"After adding salary: {employee}")

# Using update() method
employee.update({"position": "Senior Developer", "department": "IT"})
print(f"After update(): {employee}")

# Setting default value with setdefault()
employee.setdefault("experience", 5)
print(f"After setdefault('experience', 5): {employee}")

# ========== REMOVING ENTRIES ==========
print("\n" + "=" * 60)
print("4. REMOVING ENTRIES")
print("=" * 60)

data = {"a": 1, "b": 2, "c": 3, "d": 4}
print(f"Original: {data}")

# del statement
del data["b"]
print(f"After del data['b']: {data}")

# pop() - removes and returns value
removed = data.pop("d")
print(f"After pop('d'): {data} (removed: {removed})")

# popitem() - removes last item
removed_item = data.popitem()
print(f"After popitem(): {data} (removed: {removed_item})")

# clear()
data2 = {"x": 1, "y": 2}
data2.clear()
print(f"After clear(): {data2}")

# ========== DICTIONARY METHODS ==========
print("\n" + "=" * 60)
print("5. DICTIONARY METHODS")
print("=" * 60)

scores = {"Alice": 90, "Bob": 85, "Charlie": 92, "Diana": 88}

# Keys, Values, Items
print(f"Dictionary: {scores}")
print(f"keys(): {list(scores.keys())}")
print(f"values(): {list(scores.values())}")
print(f"items(): {list(scores.items())}")

# Check if key exists
print(f"\n'Alice' in scores: {'Alice' in scores}")
print(f"'Eve' in scores: {'Eve' in scores}")

# Get with default
print(f"scores.get('Alice'): {scores.get('Alice')}")
print(f"scores.get('Eve', 0): {scores.get('Eve', 0)}")

# Copy
scores_copy = scores.copy()
scores_copy["Alice"] = 95
print(f"\nOriginal: {scores}")
print(f"Modified copy: {scores_copy}")

# ========== ITERATION ==========
print("\n" + "=" * 60)
print("6. ITERATING THROUGH DICTIONARIES")
print("=" * 60)

config = {"host": "localhost", "port": 8000, "debug": True}

# Iterating over keys
print("Iterating over keys:")
for key in config:
    print(f"  {key}")

# Iterating over values
print("\nIterating over values:")
for value in config.values():
    print(f"  {value}")

# Iterating over items
print("\nIterating over items:")
for key, value in config.items():
    print(f"  {key}: {value}")

# ========== NESTED DICTIONARIES ==========
print("\n" + "=" * 60)
print("7. NESTED DICTIONARIES")
print("=" * 60)

company = {
    "name": "Tech Corp",
    "employees": {
        "dev": {"count": 5, "avg_salary": 80000},
        "sales": {"count": 3, "avg_salary": 60000}
    },
    "founded": 2020
}

print(f"Company: {company}")
print(f"Name: {company['name']}")
print(f"Dev count: {company['employees']['dev']['count']}")
print(f"Sales avg salary: {company['employees']['sales']['avg_salary']}")

# ========== DICTIONARY COMPREHENSIONS ==========
print("\n" + "=" * 60)
print("8. DICTIONARY COMPREHENSIONS")
print("=" * 60)

# Simple comprehension
squares_dict = {x: x**2 for x in range(1, 6)}
print(f"Squares: {squares_dict}")

# With condition
even_squares = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"Even squares: {even_squares}")

# From two lists
keys = ["a", "b", "c"]
values = [1, 2, 3]
combined = {k: v for k, v in zip(keys, values)}
print(f"Combined from lists: {combined}")

# Transforming keys/values
words = ["apple", "banana", "cherry"]
word_lengths = {word: len(word) for word in words}
print(f"Word lengths: {word_lengths}")

# ========== MERGING DICTIONARIES ==========
print("\n" + "=" * 60)
print("9. MERGING DICTIONARIES")
print("=" * 60)

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

# Method 1: Using update()
merged1 = dict1.copy()
merged1.update(dict2)
print(f"Using update(): {merged1}")

# Method 2: Using unpacking (Python 3.9+)
merged2 = {**dict1, **dict2}
print(f"Using unpacking: {merged2}")

# Method 3: Using | operator (Python 3.9+)
merged3 = dict1 | dict2
print(f"Using | operator: {merged3}")

# When keys overlap, later dict wins
dict3 = {"a": 1, "b": 2}
dict4 = {"b": 20, "c": 30}
merged_overlap = {**dict3, **dict4}
print(f"\nOverlapping keys: {merged_overlap}")

# ========== DEFAULT DICTIONARIES ==========
print("\n" + "=" * 60)
print("10. DEFAULT DICTIONARIES (Advanced)")
print("=" * 60)

from collections import defaultdict

# Regular dict with default int
counter = defaultdict(int)
counter["apple"] += 1
counter["banana"] += 1
counter["apple"] += 1
print(f"Counter: {dict(counter)}")

# Default list
groups = defaultdict(list)
groups["A"].append("Alice")
groups["A"].append("Andy")
groups["B"].append("Bob")
print(f"Groups: {dict(groups)}")

# ========== PRACTICAL EXAMPLES ==========
print("\n" + "=" * 60)
print("11. PRACTICAL EXAMPLES")
print("=" * 60)

# Word frequency counter
text = "hello world hello python python python"
words = text.split()
word_freq = {}
for word in words:
    word_freq[word] = word_freq.get(word, 0) + 1
print(f"Word frequency: {word_freq}")

# JSON-like data
user = {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "profile": {
        "age": 28,
        "location": "San Francisco",
        "interests": ["coding", "gaming"]
    }
}
print(f"\nUser data: {user}")
print(f"User interests: {user['profile']['interests']}")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY - DICTIONARY METHODS")
print("=" * 60)
print("""
Method              | Description
--------------------|----------------------------------------
keys()              | Return all keys
values()            | Return all values
items()             | Return key-value pairs
get(key, default)   | Get value or default
pop(key, default)   | Remove and return value
popitem()           | Remove last item
update(dict)        | Merge with another dict
clear()             | Remove all items
copy()              | Shallow copy
setdefault(key, val)| Get or set default value
fromkeys(keys, val) | Create dict from keys
""")

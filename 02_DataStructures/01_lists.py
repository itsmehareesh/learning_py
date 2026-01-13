"""
LISTS IN PYTHON
===============
Lists are ordered, mutable (changeable) collections of items.
They can contain different types of items.
"""

# ========== CREATING LISTS ==========
print("=" * 60)
print("1. CREATING LISTS")
print("=" * 60)

# Empty list
empty_list = []
print(f"Empty list: {empty_list}")

# List with integers
numbers = [1, 2, 3, 4, 5]
print(f"Numbers: {numbers}")

# List with strings
fruits = ["apple", "banana", "cherry", "date"]
print(f"Fruits: {fruits}")

# Mixed data types
mixed = [1, "hello", 3.14, True, None]
print(f"Mixed types: {mixed}")

# Using list() constructor
list_from_range = list(range(1, 6))
print(f"Using list(range(1,6)): {list_from_range}")

# Nested lists (list of lists)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(f"Nested list (matrix): {matrix}")

# ========== ACCESSING ELEMENTS ==========
print("\n" + "=" * 60)
print("2. ACCESSING ELEMENTS (Indexing)")
print("=" * 60)

items = ["apple", "banana", "cherry", "date", "elderberry"]
print(f"List: {items}")

# Positive indexing (from start)
print(f"\nPositive indexing:")
print(f"items[0]: {items[0]}")
print(f"items[1]: {items[1]}")
print(f"items[4]: {items[4]}")

# Negative indexing (from end)
print(f"\nNegative indexing:")
print(f"items[-1]: {items[-1]}")  # Last element
print(f"items[-2]: {items[-2]}")  # Second to last
print(f"items[-5]: {items[-5]}")  # Fifth from end

# ========== SLICING ==========
print("\n" + "=" * 60)
print("3. SLICING (Getting subsequences)")
print("=" * 60)

print(f"List: {items}")

print(f"\nitems[0:3]:      {items[0:3]}")    # From 0 to 2 (3 not included)
print(f"items[1:4]:      {items[1:4]}")    # From 1 to 3 (4 not included)
print(f"items[:3]:       {items[:3]}")     # From start to 2
print(f"items[2:]:       {items[2:]}")     # From 2 to end
print(f"items[-2:]:      {items[-2:]}")    # Last 2 elements
print(f"items[::2]:      {items[::2]}")    # Every 2nd element
print(f"items[::-1]:     {items[::-1]}")   # Reverse list
print(f"items[1:4:2]:    {items[1:4:2]}")  # From 1 to 3 with step 2

# ========== MODIFYING LISTS ==========
print("\n" + "=" * 60)
print("4. MODIFYING LISTS")
print("=" * 60)

colors = ["red", "green", "blue"]
print(f"Original: {colors}")

# Changing an element
colors[0] = "yellow"
print(f"After colors[0] = 'yellow': {colors}")

# Changing multiple elements
colors[1:3] = ["orange", "purple"]
print(f"After colors[1:3] = ['orange', 'purple']: {colors}")

# Adding elements
print(f"\nAdding elements:")
colors2 = ["red", "green", "blue"]
colors2.append("yellow")
print(f"After append('yellow'): {colors2}")

colors2.extend(["pink", "white"])
print(f"After extend(['pink', 'white']): {colors2}")

colors2.insert(2, "black")
print(f"After insert(2, 'black'): {colors2}")

# Removing elements
print(f"\nRemoving elements:")
colors3 = ["red", "green", "blue", "yellow", "green"]
colors3.remove("green")
print(f"After remove('green'): {colors3}")  # Removes first occurrence

removed = colors3.pop()
print(f"After pop(): {colors3} (removed: {removed})")

removed = colors3.pop(0)
print(f"After pop(0): {colors3} (removed: {removed})")

colors4 = ["a", "b", "c", "d"]
del colors4[1]
print(f"After del colors4[1]: {colors4}")

colors5 = ["a", "b", "c", "d", "e"]
del colors5[1:3]
print(f"After del colors5[1:3]: {colors5}")

colors6 = ["a", "b", "c", "d"]
colors6.clear()
print(f"After clear(): {colors6}")

# ========== LIST METHODS ==========
print("\n" + "=" * 60)
print("5. USEFUL LIST METHODS")
print("=" * 60)

# Sorting
nums = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Original: {nums}")
nums.sort()
print(f"After sort(): {nums}")

nums2 = [3, 1, 4, 1, 5]
nums2.sort(reverse=True)
print(f"After sort(reverse=True): {nums2}")

# Count occurrences
print(f"\nCount method:")
nums3 = [1, 2, 2, 3, 2, 4]
print(f"List: {nums3}")
print(f"count(2): {nums3.count(2)}")

# Index (find position)
print(f"\nIndex method:")
print(f"index(3): {nums3.index(3)}")

# Copying lists
print(f"\nCopying lists:")
original = [1, 2, 3]
copy1 = original.copy()  # Shallow copy
copy2 = original[:]      # Shallow copy via slicing
copy3 = list(original)   # Shallow copy via list()

original[0] = 999
print(f"Changed original to {original}")
print(f"copy1: {copy1} (unchanged)")
print(f"copy2: {copy2} (unchanged)")

# Reversing
print(f"\nReversing:")
letters = ["a", "b", "c", "d"]
letters.reverse()
print(f"After reverse(): {letters}")

# ========== LIST COMPREHENSIONS ==========
print("\n" + "=" * 60)
print("6. LIST COMPREHENSIONS (Concise list creation)")
print("=" * 60)

# Basic comprehension
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")

# With condition
evens = [x for x in range(1, 11) if x % 2 == 0]
print(f"Even numbers 1-10: {evens}")

# With transformation
words = ["hello", "world", "python"]
upper_words = [w.upper() for w in words]
print(f"Uppercase: {upper_words}")

# Nested comprehension
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
print(f"Multiplication table:\n{matrix}")

# ========== LIST OPERATIONS ==========
print("\n" + "=" * 60)
print("7. LIST OPERATIONS")
print("=" * 60)

list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Concatenation
combined = list1 + list2
print(f"{list1} + {list2} = {combined}")

# Repetition
repeated = [1, 2] * 3
print(f"[1, 2] * 3 = {repeated}")

# Length
print(f"len({combined}): {len(combined)}")

# Min and Max
nums = [3, 1, 4, 1, 5, 9]
print(f"List: {nums}")
print(f"min(): {min(nums)}")
print(f"max(): {max(nums)}")
print(f"sum(): {sum(nums)}")

# Membership
print(f"\n5 in {nums}: {5 in nums}")
print(f"10 not in {nums}: {10 not in nums}")

# ========== ITERATION ==========
print("\n" + "=" * 60)
print("8. ITERATING THROUGH LISTS")
print("=" * 60)

fruits = ["apple", "banana", "cherry"]

# Simple loop
print("Simple loop:")
for fruit in fruits:
    print(f"  {fruit}")

# With index
print("\nWith enumerate():")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# While loop with index
print("\nWhile loop with index:")
i = 0
while i < len(fruits):
    print(f"  {i}: {fruits[i]}")
    i += 1

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY - LIST METHODS")
print("=" * 60)
print("""
Method          | Description
----------------|----------------------------------------
append(x)       | Add item to end
extend(iterable)| Add all items from iterable
insert(i, x)    | Insert item at index i
remove(x)       | Remove first occurrence of x
pop([i])        | Remove and return item at index i
clear()         | Remove all items
index(x)        | Return index of first x
count(x)        | Count occurrences of x
sort()          | Sort list in place
reverse()       | Reverse list in place
copy()          | Return shallow copy
""")

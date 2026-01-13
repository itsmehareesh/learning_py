"""
SETS IN PYTHON
==============
Sets are unordered collections of unique items.
Duplicates are automatically removed.
"""

# ========== CREATING SETS ==========
print("=" * 60)
print("1. CREATING SETS")
print("=" * 60)

# Creating sets
set1 = {1, 2, 3, 4, 5}
print(f"Set with integers: {set1}")

set2 = {"apple", "banana", "cherry"}
print(f"Set with strings: {set2}")

# Mixed types
set3 = {1, "hello", 3.14, True}
print(f"Mixed types: {set3}")

# Using set() constructor
set_from_list = set([1, 2, 2, 3, 3, 3])
print(f"From list (duplicates removed): {set_from_list}")

# Empty set (must use set(), not {})
empty_set = set()
print(f"Empty set: {empty_set}")

# Set from string
set_from_str = set("hello")
print(f"From string 'hello': {set_from_str}")

# ========== PROPERTIES OF SETS ==========
print("\n" + "=" * 60)
print("2. SET PROPERTIES")
print("=" * 60)

# Unordered (no indexing)
my_set = {3, 1, 4, 1, 5}
print(f"Set: {my_set}")
print(f"Sets are unordered (order may vary in output)")

# Unique elements only
duplicates = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique = set(duplicates)
print(f"\nList with duplicates: {duplicates}")
print(f"Converted to set: {unique}")

# Only hashable items allowed (no lists, dicts)
try:
    bad_set = {1, 2, [3, 4]}
except TypeError as e:
    print(f"\nError with unhashable item: {e}")

# ========== SET OPERATIONS ==========
print("\n" + "=" * 60)
print("3. BASIC SET OPERATIONS")
print("=" * 60)

# Length
my_set = {10, 20, 30, 40}
print(f"Set: {my_set}")
print(f"len(): {len(my_set)}")

# Membership
print(f"\n20 in my_set: {20 in my_set}")
print(f"50 in my_set: {50 in my_set}")

# Iteration
print(f"\nIteration:")
for item in my_set:
    print(f"  {item}")

# ========== ADDING AND REMOVING ==========
print("\n" + "=" * 60)
print("4. ADDING AND REMOVING ELEMENTS")
print("=" * 60)

colors = {"red", "green", "blue"}
print(f"Original: {colors}")

# add()
colors.add("yellow")
print(f"After add('yellow'): {colors}")

# Trying to add duplicate (no effect)
colors.add("red")
print(f"After add('red'): {colors}")

# update() - add multiple items
colors.update(["pink", "purple"])
print(f"After update(['pink', 'purple']): {colors}")

# remove() - raises error if not found
colors_copy = colors.copy()
colors_copy.remove("yellow")
print(f"After remove('yellow'): {colors_copy}")

# discard() - no error if not found
colors_copy.discard("black")
print(f"After discard('black'): {colors_copy}")

# pop() - removes arbitrary element
colors_copy2 = {"a", "b", "c"}
removed = colors_copy2.pop()
print(f"After pop(): {colors_copy2} (removed: {removed})")

# clear()
temp = {1, 2, 3}
temp.clear()
print(f"After clear(): {temp}")

# ========== SET MATHEMATICAL OPERATIONS ==========
print("\n" + "=" * 60)
print("5. MATHEMATICAL SET OPERATIONS")
print("=" * 60)

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(f"Set A: {A}")
print(f"Set B: {B}")

# Union - all elements from both sets
union = A | B
union_method = A.union(B)
print(f"\nUnion (A | B): {union}")
print(f"Union (A.union(B)): {union_method}")

# Intersection - common elements
intersection = A & B
intersection_method = A.intersection(B)
print(f"\nIntersection (A & B): {intersection}")
print(f"Intersection (A.intersection(B)): {intersection_method}")

# Difference - elements in A but not in B
difference = A - B
difference_method = A.difference(B)
print(f"\nDifference (A - B): {difference}")
print(f"Difference (A.difference(B)): {difference_method}")

# Symmetric difference - elements in either but not both
sym_diff = A ^ B
sym_diff_method = A.symmetric_difference(B)
print(f"\nSymmetric difference (A ^ B): {sym_diff}")
print(f"Symmetric difference (A.symmetric_difference(B)): {sym_diff_method}")

# ========== SET COMPARISONS ==========
print("\n" + "=" * 60)
print("6. SET COMPARISONS")
print("=" * 60)

set1 = {1, 2, 3}
set2 = {1, 2, 3}
set3 = {1, 2, 3, 4}
set4 = {1, 2}

print(f"set1 = {set1}")
print(f"set2 = {set2}")
print(f"set3 = {set3}")
print(f"set4 = {set4}")

# Equality
print(f"\nset1 == set2: {set1 == set2}")
print(f"set1 == set3: {set1 == set3}")

# Subset
print(f"\nset4.issubset(set1): {set4.issubset(set1)}")
print(f"set1.issubset(set3): {set1.issubset(set3)}")
print(f"set1 <= set3: {set1 <= set3}")

# Superset
print(f"\nset1.issuperset(set4): {set1.issuperset(set4)}")
print(f"set3.issuperset(set1): {set3.issuperset(set1)}")
print(f"set3 >= set1: {set3 >= set1}")

# Disjoint (no common elements)
set5 = {5, 6}
print(f"\nset1.isdisjoint(set5): {set1.isdisjoint(set5)}")
print(f"set1.isdisjoint(set4): {set1.isdisjoint(set4)}")

# ========== FROZEN SETS ==========
print("\n" + "=" * 60)
print("7. FROZEN SETS (Immutable sets)")
print("=" * 60)

# Creating frozen set
frozen = frozenset([1, 2, 3, 4])
print(f"Frozen set: {frozen}")
print(f"Type: {type(frozen)}")

# Frozen sets are immutable
try:
    frozen.add(5)
except AttributeError as e:
    print(f"Error: {e}")

# Can be used as dict keys
set_dict = {frozenset([1, 2]): "pair", frozenset([3, 4, 5]): "triple"}
print(f"Dictionary with frozenset keys: {set_dict}")

# Frozen sets support mathematical operations
fs1 = frozenset([1, 2, 3])
fs2 = frozenset([3, 4, 5])
print(f"fs1 | fs2: {fs1 | fs2}")
print(f"fs1 & fs2: {fs1 & fs2}")

# ========== PRACTICAL EXAMPLES ==========
print("\n" + "=" * 60)
print("8. PRACTICAL EXAMPLES")
print("=" * 60)

# Finding unique elements
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_count = len(set(numbers))
print(f"List: {numbers}")
print(f"Unique elements: {unique_count}")

# Common elements
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = set(list1) & set(list2)
print(f"\nList 1: {list1}")
print(f"List 2: {list2}")
print(f"Common elements: {common}")

# Removing duplicates while preserving order
items = [1, 2, 2, 3, 1, 4, 2, 5]
seen = set()
unique_ordered = []
for item in items:
    if item not in seen:
        unique_ordered.append(item)
        seen.add(item)
print(f"\nOriginal: {items}")
print(f"Unique (ordered): {unique_ordered}")

# Finding unique characters
text = "hello world"
chars = set(text) - {' '}
print(f"\nText: '{text}'")
print(f"Unique characters (excluding space): {sorted(chars)}")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY - SET METHODS")
print("=" * 60)
print("""
Method              | Description
--------------------|----------------------------------------
add(x)              | Add element x
remove(x)           | Remove x (error if not found)
discard(x)          | Remove x (no error if not found)
pop()               | Remove arbitrary element
clear()             | Remove all elements
union(set)          | Return union (A | B)
intersection(set)   | Return intersection (A & B)
difference(set)     | Return difference (A - B)
symmetric_diff(set) | Return symmetric difference (A ^ B)
issubset(set)       | Check if subset
issuperset(set)     | Check if superset
isdisjoint(set)     | Check if no common elements
copy()              | Return shallow copy
""")

print("\n" + "=" * 60)
print("SETS VS OTHER COLLECTIONS")
print("=" * 60)
print("""
Feature         | List  | Tuple | Dict  | Set
----------------|-------|-------|-------|-------
Ordered         | Yes   | Yes   | Yes   | No
Mutable         | Yes   | No    | Yes   | Yes
Unique items    | No    | No    | Keys  | Yes
Hashable        | No    | Yes   | No    | No
Use case        | Data  | Fixed | Map   | Unique
""")

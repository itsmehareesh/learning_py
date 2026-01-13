"""
LOOPS IN PYTHON
===============
Loops allow you to execute code multiple times.
"""

# ========== FOR LOOPS ==========
print("=" * 60)
print("1. FOR LOOPS - Iterate over sequences")
print("=" * 60)

# Loop through a list
fruits = ["apple", "banana", "cherry"]
print("Loop through list:")
for fruit in fruits:
    print(f"  {fruit}")

# Loop through a string
print("\nLoop through string:")
word = "Python"
for letter in word:
    print(f"  {letter}")

# Loop with range()
print("\nLoop with range(1, 6):")
for i in range(1, 6):
    print(f"  {i}")

# range() variations
print("\nrange() variations:")
print(f"range(5): {list(range(5))}")          # 0 to 4
print(f"range(1, 6): {list(range(1, 6))}")    # 1 to 5
print(f"range(0, 10, 2): {list(range(0, 10, 2))}")  # 0, 2, 4, 6, 8

# ========== ENUMERATE ==========
print("\n" + "=" * 60)
print("2. ENUMERATE - Get index and value")
print("=" * 60)

colors = ["red", "green", "blue"]
print("Using enumerate():")
for index, color in colors:
    print(f"  Index {index}: {color}")

# With custom start
print("\nWith start=1:")
for index, color in enumerate(colors, start=1):
    print(f"  {index}. {color}")

# ========== WHILE LOOPS ==========
print("\n" + "=" * 60)
print("3. WHILE LOOPS - Repeat while condition is true")
print("=" * 60)

# Simple while loop
count = 1
print("While count <= 3:")
while count <= 3:
    print(f"  Count: {count}")
    count += 1

# User input example
print("\nWhile loop with countdown:")
n = 3
while n > 0:
    print(f"  {n}")
    n -= 1
print("  Blastoff!")

# ========== BREAK STATEMENT ==========
print("\n" + "=" * 60)
print("4. BREAK - Exit loop early")
print("=" * 60)

# Break in for loop
print("Find number 3:")
for num in range(1, 10):
    if num == 3:
        print(f"  Found {num}, breaking!")
        break
    print(f"  {num}")

# Break in while loop
print("\nWhile loop with break:")
i = 0
while True:
    if i == 5:
        print(f"  Reached {i}, breaking!")
        break
    print(f"  {i}")
    i += 1

# Search example
print("\nSearching in list:")
numbers = [2, 4, 6, 8, 5, 12]
search_num = 8
for num in numbers:
    if num == search_num:
        print(f"  Found {search_num}!")
        break
    print(f"  Checking {num}")

# ========== CONTINUE STATEMENT ==========
print("\n" + "=" * 60)
print("5. CONTINUE - Skip to next iteration")
print("=" * 60)

# Skip even numbers
print("Skip even numbers:")
for num in range(1, 6):
    if num % 2 == 0:
        print(f"  Skipping {num}")
        continue
    print(f"  {num}")

# Skip specific values
print("\nSkip 'banana':")
fruits = ["apple", "banana", "cherry", "date"]
for fruit in fruits:
    if fruit == "banana":
        continue
    print(f"  {fruit}")

# ========== NESTED LOOPS ==========
print("\n" + "=" * 60)
print("6. NESTED LOOPS")
print("=" * 60)

# Multiplication table
print("3x3 Multiplication table:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"  {i}x{j}={i*j}", end=" | ")
    print()  # New line after inner loop

# Nested with lists
print("\nNested lists:")
matrix = [[1, 2], [3, 4], [5, 6]]
for row in matrix:
    for num in row:
        print(f"  {num}")

# Finding duplicates
print("\nFinding duplicates:")
list1 = [1, 2, 3]
list2 = [2, 3, 4]
for item1 in list1:
    for item2 in list2:
        if item1 == item2:
            print(f"  Common: {item1}")

# ========== ELSE WITH LOOPS ==========
print("\n" + "=" * 60)
print("7. ELSE WITH LOOPS")
print("=" * 60)

# For-else: else runs if loop completes normally
print("For-else (number found):")
numbers = [1, 2, 3, 4, 5]
search = 3
for num in numbers:
    if num == search:
        print(f"  Found {search}")
        break
else:
    print("  Number not found")

print("\nFor-else (number not found):")
search = 10
for num in numbers:
    if num == search:
        print(f"  Found {search}")
        break
else:
    print("  Number not found")

# While-else
print("\nWhile-else:")
i = 0
while i < 3:
    print(f"  Iteration {i}")
    i += 1
else:
    print("  Loop completed")

# ========== ZIP FUNCTION ==========
print("\n" + "=" * 60)
print("8. ZIP - Iterate over multiple sequences")
print("=" * 60)

names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]

print("Using zip():")
for name, age in zip(names, ages):
    print(f"  {name}: {age} years old")

# Zip with different lengths
list1 = [1, 2, 3]
list2 = ["a", "b"]
print("\nZip with different lengths:")
for item1, item2 in zip(list1, list2):
    print(f"  {item1}: {item2}")

# ========== PRACTICAL EXAMPLES ==========
print("\n" + "=" * 60)
print("9. PRACTICAL EXAMPLES")
print("=" * 60)

# Sum of numbers
print("Sum numbers 1-5:")
total = 0
for i in range(1, 6):
    total += i
print(f"  Total: {total}")

# Factorial
print("\nFactorial of 5:")
n = 5
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"  {n}! = {factorial}")

# Pattern printing
print("\nRight triangle pattern:")
for i in range(1, 4):
    for j in range(i):
        print("*", end="")
    print()

# Fibonacci sequence
print("\nFibonacci (first 10):")
a, b = 0, 1
for _ in range(10):
    print(a, end=" ")
    a, b = b, a + b
print()

# Processing list of dictionaries
print("\nProcessing students:")
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78}
]

for student in students:
    status = "Pass" if student["score"] >= 80 else "Fail"
    print(f"  {student['name']}: {student['score']} - {status}")

# ========== LOOP PERFORMANCE ==========
print("\n" + "=" * 60)
print("10. LOOP PERFORMANCE TIPS")
print("=" * 60)

import time

# Tip 1: Use range() instead of manually incrementing
print("Efficient way (range):")
start = time.time()
for i in range(1000):
    pass
end = time.time()
print(f"  Time: {(end-start)*1000:.4f}ms")

# Tip 2: List comprehension is faster than loops
print("\nList comprehension vs loop:")
start = time.time()
result = [x**2 for x in range(1000)]
end = time.time()
print(f"  Comprehension time: {(end-start)*1000:.4f}ms")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("""
Loop Type       | Usage
----------------|-----------------------------------------------
for item in seq:| Iterate over sequence
for i in range()| Loop specific number of times
while condition:| Repeat while condition is true
break           | Exit loop immediately
continue        | Skip to next iteration
else            | Execute if loop completes normally
for...else      | else runs if no break occurred
nested loops    | Loop inside another loop
enumerate()     | Get index and value
zip()           | Iterate multiple sequences together
""")

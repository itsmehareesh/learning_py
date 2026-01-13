"""
OPERATORS IN PYTHON
===================
Operators are special symbols that perform operations on values.
"""

# ========== ARITHMETIC OPERATORS ==========
print("=" * 60)
print("1. ARITHMETIC OPERATORS")
print("=" * 60)

a = 20
b = 3

print(f"a = {a}, b = {b}")
print(f"Addition (+):       {a} + {b} = {a + b}")
print(f"Subtraction (-):    {a} - {b} = {a - b}")
print(f"Multiplication (*): {a} * {b} = {a * b}")
print(f"Division (/):       {a} / {b} = {a / b}")
print(f"Floor Division (//):{a} // {b} = {a // b}")
print(f"Modulus (%):        {a} % {b} = {a % b}")
print(f"Power (**):         {a} ** {b} = {a ** b}")

# ========== COMPARISON OPERATORS ==========
print("\n" + "=" * 60)
print("2. COMPARISON OPERATORS (Return True/False)")
print("=" * 60)

x = 10
y = 5

print(f"x = {x}, y = {y}")
print(f"x == y (equal):          {x == y}")
print(f"x != y (not equal):      {x != y}")
print(f"x > y (greater than):    {x > y}")
print(f"x < y (less than):       {x < y}")
print(f"x >= y (greater/equal):  {x >= y}")
print(f"x <= y (less/equal):     {x <= y}")

# String comparison
print(f"\nString comparison:")
print(f"'apple' == 'apple':  {'apple' == 'apple'}")
print(f"'apple' < 'banana':  {'apple' < 'banana'}")

# ========== LOGICAL OPERATORS ==========
print("\n" + "=" * 60)
print("3. LOGICAL OPERATORS (and, or, not)")
print("=" * 60)

p = True
q = False

print(f"p = {p}, q = {q}")
print(f"p and q:        {p and q}")
print(f"p or q:         {p or q}")
print(f"not p:          {not p}")
print(f"not q:          {not q}")

# Practical examples
age = 25
income = 50000
print(f"\nPractical example: age = {age}, income = {income}")
print(f"age > 18 and income > 30000: {age > 18 and income > 30000}")
print(f"age < 18 or income < 30000:  {age < 18 or income < 30000}")
print(f"not (age < 18):              {not (age < 18)}")

# ========== ASSIGNMENT OPERATORS ==========
print("\n" + "=" * 60)
print("4. ASSIGNMENT OPERATORS")
print("=" * 60)

n = 10
print(f"Initial value: n = {n}")

n += 5  # n = n + 5
print(f"n += 5  → n = {n}")

n -= 3  # n = n - 3
print(f"n -= 3  → n = {n}")

n *= 2  # n = n * 2
print(f"n *= 2  → n = {n}")

n //= 4  # n = n // 4
print(f"n //= 4 → n = {n}")

n **= 2  # n = n ** 2
print(f"n **= 2 → n = {n}")

n %= 5  # n = n % 5
print(f"n %= 5  → n = {n}")

# ========== IDENTITY OPERATORS ==========
print("\n" + "=" * 60)
print("5. IDENTITY OPERATORS (is, is not)")
print("=" * 60)

list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(f"list1 = {list1}")
print(f"list2 = {list2}")
print(f"list3 = list1")

print(f"\nlist1 == list2 (same value):      {list1 == list2}")
print(f"list1 is list2 (same object):     {list1 is list2}")
print(f"list1 is list3 (same object):     {list1 is list3}")
print(f"list1 is not list2:               {list1 is not list2}")

# ========== MEMBERSHIP OPERATORS ==========
print("\n" + "=" * 60)
print("6. MEMBERSHIP OPERATORS (in, not in)")
print("=" * 60)

my_list = [1, 2, 3, 4, 5]
my_string = "Hello"
my_dict = {"name": "John", "age": 25}

print(f"my_list = {my_list}")
print(f"my_string = '{my_string}'")
print(f"my_dict = {my_dict}")

print(f"\n3 in my_list:          {3 in my_list}")
print(f"10 in my_list:         {10 in my_list}")
print(f"10 not in my_list:     {10 not in my_list}")

print(f"\n'H' in my_string:      {'H' in my_string}")
print(f"'xyz' in my_string:    {'xyz' in my_string}")

print(f"\n'name' in my_dict:     {'name' in my_dict}")
print(f"'John' in my_dict:     {'John' in my_dict}")  # Checks keys, not values

# ========== BITWISE OPERATORS ==========
print("\n" + "=" * 60)
print("7. BITWISE OPERATORS (for binary operations)")
print("=" * 60)

a = 5      # Binary: 0101
b = 3      # Binary: 0011

print(f"a = {a} (binary: {bin(a)})")
print(f"b = {b} (binary: {bin(b)})")

print(f"\na & b (AND):        {a & b} (binary: {bin(a & b)})")
print(f"a | b (OR):         {a | b} (binary: {bin(a | b)})")
print(f"a ^ b (XOR):        {a ^ b} (binary: {bin(a ^ b)})")
print(f"~a (NOT):           {~a}")
print(f"a << 1 (Left shift): {a << 1} (binary: {bin(a << 1)})")
print(f"a >> 1 (Right shift):{a >> 1} (binary: {bin(a >> 1)})")

# ========== OPERATOR PRECEDENCE ==========
print("\n" + "=" * 60)
print("8. OPERATOR PRECEDENCE")
print("=" * 60)

print("""
Order of Evaluation (Highest to Lowest):
1. ** (Exponentiation)
2. +x, -x, ~x (Unary operators)
3. *, /, //, % (Multiplication, Division, Floor Division, Modulus)
4. +, - (Addition, Subtraction)
5. <<, >> (Bitwise shifts)
6. & (Bitwise AND)
7. ^ (Bitwise XOR)
8. | (Bitwise OR)
9. ==, !=, <, >, <=, >= (Comparison)
10. is, is not, in, not in (Identity, Membership)
11. not (Logical NOT)
12. and (Logical AND)
13. or (Logical OR)
""")

# Examples
print("Examples:")
print(f"2 + 3 * 4 = {2 + 3 * 4}")  # Multiplication before addition
print(f"(2 + 3) * 4 = {(2 + 3) * 4}")  # Parentheses change precedence
print(f"2 ** 3 ** 2 = {2 ** 3 ** 2}")  # Right to left: 2 ** (3 ** 2)
print(f"10 - 5 - 2 = {10 - 5 - 2}")  # Left to right: (10 - 5) - 2

# ========== CHAINING COMPARISONS ==========
print("\n" + "=" * 60)
print("9. CHAINING COMPARISONS")
print("=" * 60)

score = 75
print(f"score = {score}")
print(f"50 < score < 100:    {50 < score < 100}")
print(f"60 <= score <= 75:   {60 <= score <= 75}")
print(f"score == 75 == 1 * 75: {score == 75 == 1 * 75}")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY OF OPERATORS")
print("=" * 60)
print("""
Category     | Operators
-------------|------------------------------------------
Arithmetic   | +, -, *, /, //, %, **
Comparison   | ==, !=, <, >, <=, >=
Logical      | and, or, not
Assignment   | =, +=, -=, *=, /=, //=, %=, **=
Identity     | is, is not
Membership   | in, not in
Bitwise      | &, |, ^, ~, <<, >>
""")

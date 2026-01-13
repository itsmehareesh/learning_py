"""
ADVANCED PYTHON CONCEPTS
========================
Decorators, Generators, List Comprehensions, and more.
"""

# ========== LIST COMPREHENSIONS ==========
print("=" * 60)
print("1. LIST COMPREHENSIONS")
print("=" * 60)

# Basic comprehension
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")

# With condition
evens = [x for x in range(1, 11) if x % 2 == 0]
print(f"Even numbers: {evens}")

# With transformation
words = ["hello", "world", "python"]
uppercase = [w.upper() for w in words]
print(f"Uppercase: {uppercase}")

# Nested comprehension
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
print(f"Matrix:\n{matrix}")

# ========== DICTIONARY COMPREHENSIONS ==========
print("\n" + "=" * 60)
print("2. DICTIONARY COMPREHENSIONS")
print("=" * 60)

# Create dictionary from list
keys = ["a", "b", "c"]
values = [1, 2, 3]
dict_from_lists = {k: v for k, v in zip(keys, values)}
print(f"From lists: {dict_from_lists}")

# Transform values
numbers = [1, 2, 3, 4, 5]
squared_dict = {x: x**2 for x in numbers}
print(f"Squared: {squared_dict}")

# Conditional
numbers_with_parity = {x: "even" if x % 2 == 0 else "odd" for x in range(1, 6)}
print(f"Parity: {numbers_with_parity}")

# ========== SET COMPREHENSIONS ==========
print("\n" + "=" * 60)
print("3. SET COMPREHENSIONS")
print("=" * 60)

# Remove duplicates and create set
numbers = [1, 2, 2, 3, 3, 3, 4]
unique = {x for x in numbers}
print(f"Unique: {unique}")

# Comprehension with condition
primes = {x for x in range(2, 20) if all(x % i != 0 for i in range(2, x))}
print(f"Primes < 20: {sorted(primes)}")

# ========== GENERATORS ==========
print("\n" + "=" * 60)
print("4. GENERATORS - Memory efficient iteration")
print("=" * 60)

# Generator function
def count_up_to(n):
    i = 0
    while i < n:
        yield i
    i += 1

print("Generator:")
gen = count_up_to(5)
print(f"Generator object: {gen}")
print(f"Next value: {next(gen)}")
print(f"Next value: {next(gen)}")

# Convert to list
gen2 = count_up_to(5)
print(f"All values: {list(gen2)}")

# Generator in loop
print("\nUsing in loop:")
for i in count_up_to(3):
    print(f"  {i}")

# Fibonacci generator
def fibonacci(n):
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1

print("\nFibonacci (10 numbers):")
fib_gen = fibonacci(10)
print(list(fib_gen))

# ========== GENERATOR EXPRESSIONS ==========
print("\n" + "=" * 60)
print("5. GENERATOR EXPRESSIONS")
print("=" * 60)

# Like list comprehension but memory efficient
gen_expr = (x**2 for x in range(5))
print(f"Generator expression: {gen_expr}")
print(f"Values: {list(gen_expr)}")

# Sum without creating list
large_sum = sum(x**2 for x in range(1000000))
print(f"Sum of squares (1 to 1000000): {large_sum}")

# ========== DECORATORS ==========
print("\n" + "=" * 60)
print("6. DECORATORS - Modify function behavior")
print("=" * 60)

# Simple decorator
def my_decorator(func):
    def wrapper():
        print("Something before function")
        func()
        print("Something after function")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()

# Decorator with arguments
def my_decorator_with_args(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}")
        return result
    return wrapper

@my_decorator_with_args
def add(a, b):
    return a + b

result = add(5, 3)
print(f"Result: {result}")

# ========== MULTIPLE DECORATORS ==========
print("\n" + "=" * 60)
print("7. MULTIPLE DECORATORS")
print("=" * 60)

def decorator1(func):
    def wrapper():
        print("Decorator 1 - Before")
        func()
        print("Decorator 1 - After")
    return wrapper

def decorator2(func):
    def wrapper():
        print("Decorator 2 - Before")
        func()
        print("Decorator 2 - After")
    return wrapper

@decorator1
@decorator2
def greet():
    print("Hello!")

greet()

# ========== PRACTICAL DECORATORS ==========
print("\n" + "=" * 60)
print("8. PRACTICAL DECORATORS")
print("=" * 60)

# Timing decorator
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution time: {(end - start) * 1000:.2f}ms")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.1)
    return "Done"

slow_function()

# Retry decorator
def retry(times=3):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == times:
                        raise
                    print(f"Attempt {attempt} failed, retrying...")
        return wrapper
    return decorator

# ========== LAMBDA FUNCTIONS ADVANCED ==========
print("\n" + "=" * 60)
print("9. LAMBDA FUNCTIONS - Advanced")
print("=" * 60)

# Map with lambda
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(f"Doubled: {doubled}")

# Filter with lambda
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odds = list(filter(lambda x: x % 2 != 0, numbers))
print(f"Odd numbers: {odds}")

# Reduce with lambda
from functools import reduce
product = reduce(lambda x, y: x * y, [1, 2, 3, 4, 5])
print(f"Product: {product}")

# Sort with lambda
students = [("Alice", 85), ("Bob", 75), ("Charlie", 90)]
sorted_by_score = sorted(students, key=lambda x: x[1])
print(f"Sorted by score: {sorted_by_score}")

# ========== MAP, FILTER, REDUCE ==========
print("\n" + "=" * 60)
print("10. MAP, FILTER, REDUCE")
print("=" * 60)

# Map - transform elements
numbers = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, numbers))
print(f"Squared: {squared}")

# Filter - select elements
numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Evens: {evens}")

# Reduce - aggregate to single value
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda x, y: x + y, numbers)
print(f"Sum: {total}")

# ========== CLOSURES ==========
print("\n" + "=" * 60)
print("11. CLOSURES - Functions that capture variables")
print("=" * 60)

def outer(x):
    def inner(y):
        return x + y
    return inner

add_5 = outer(5)
print(f"add_5(3): {add_5(3)}")
print(f"add_5(10): {add_5(10)}")

# Practical closure
def multiplier(n):
    def multiply(x):
        return x * n
    return multiply

times_3 = multiplier(3)
times_5 = multiplier(5)

print(f"times_3(10): {times_3(10)}")
print(f"times_5(10): {times_5(10)}")

# ========== *args AND **kwargs ADVANCED ==========
print("\n" + "=" * 60)
print("12. ADVANCED *args AND **kwargs")
print("=" * 60)

def print_all(*args, **kwargs):
    print(f"Positional args: {args}")
    print(f"Keyword args: {kwargs}")

print_all(1, 2, 3, name="John", age=30)

# Unpacking
def add(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
result = add(*numbers)
print(f"\nadd(*[1, 2, 3]): {result}")

data = {"a": 10, "b": 20, "c": 30}
result = add(**data)
print(f"add(**{data}): {result}")

# ========== TYPE HINTS ==========
print("\n" + "=" * 60)
print("13. TYPE HINTS (Python 3.5+)")
print("=" * 60)

def greet(name: str) -> str:
    """Greet a person."""
    return f"Hello, {name}!"

def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

def process_data(items: list[int]) -> dict:
    """Process a list of integers."""
    return {
        "count": len(items),
        "sum": sum(items),
        "average": sum(items) / len(items) if items else 0
    }

print(greet("Alice"))
print(add_numbers(5, 3))
print(process_data([1, 2, 3, 4, 5]))

# ========== ITERTOOLS ==========
print("\n" + "=" * 60)
print("14. ITERTOOLS - Efficient iterations")
print("=" * 60)

from itertools import combinations, permutations, chain

# Combinations
items = [1, 2, 3]
combs = list(combinations(items, 2))
print(f"Combinations of {items}: {combs}")

# Permutations
perms = list(permutations([1, 2], 2))
print(f"Permutations: {perms}")

# Chain (concatenate iterables)
list1 = [1, 2, 3]
list2 = [4, 5, 6]
chained = list(chain(list1, list2))
print(f"Chained: {chained}")

# ========== PRACTICAL EXAMPLE ==========
print("\n" + "=" * 60)
print("15. PRACTICAL EXAMPLE - Data Processing Pipeline")
print("=" * 60)

# Process raw data through pipeline
def parse_csv_line(line):
    return [int(x) if x.isdigit() else x for x in line.split(",")]

def filter_positive(item):
    return isinstance(item, int) and item > 0

def double_numbers(data):
    return [x * 2 if isinstance(x, int) else x for x in data]

# Sample data
raw_data = ["1,apple,-5,10", "3,banana,7,2"]

# Process
for line in raw_data:
    parsed = parse_csv_line(line)
    positive = list(filter(filter_positive, parsed))
    doubled = double_numbers(parsed)
    print(f"Raw: {line}")
    print(f"  Parsed: {parsed}")
    print(f"  Doubled: {doubled}")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY - ADVANCED CONCEPTS")
print("=" * 60)
print("""
Concept                 | Use Case
------------------------|------------------------------------------
List comprehension      | Concise list creation
Dictionary comprehension| Concise dictionary creation
Generators              | Memory-efficient iteration
Decorators              | Modify function behavior
Lambda functions        | Anonymous functions
map/filter/reduce       | Functional programming
Closures                | Functions capturing variables
Type hints               | Document expected types
*args/**kwargs          | Variable arguments
Itertools               | Efficient iterations
""")

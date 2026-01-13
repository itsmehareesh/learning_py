"""
EXCEPTION HANDLING IN PYTHON
============================
Exception handling allows you to handle errors gracefully.
"""

# ========== TRY-EXCEPT ==========
print("=" * 60)
print("1. TRY-EXCEPT - Handle errors")
print("=" * 60)

# Simple try-except
try:
    result = 10 / 2
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Cannot divide by zero!")

# This will trigger the exception
print("\nDividing by zero:")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

# ========== DIFFERENT EXCEPTION TYPES ==========
print("\n" + "=" * 60)
print("2. DIFFERENT EXCEPTION TYPES")
print("=" * 60)

# ValueError
print("ValueError example:")
try:
    age = int("twenty")
except ValueError:
    print("Error: Could not convert string to integer")

# IndexError
print("\nIndexError example:")
try:
    items = [1, 2, 3]
    print(items[10])
except IndexError:
    print("Error: Index out of range")

# KeyError
print("\nKeyError example:")
try:
    person = {"name": "John", "age": 30}
    print(person["email"])
except KeyError:
    print("Error: Key not found in dictionary")

# AttributeError
print("\nAttributeError example:")
try:
    text = "hello"
    print(text.non_existent_method())
except AttributeError:
    print("Error: Attribute does not exist")

# TypeError
print("\nTypeError example:")
try:
    result = "hello" + 5
except TypeError:
    print("Error: Cannot concatenate string and integer")

# ========== MULTIPLE EXCEPT BLOCKS ==========
print("\n" + "=" * 60)
print("3. MULTIPLE EXCEPT BLOCKS")
print("=" * 60)

def process_data(data_type):
    try:
        if data_type == "divide":
            result = 10 / 0
        elif data_type == "index":
            items = [1, 2, 3]
            print(items[10])
        elif data_type == "convert":
            age = int("not_a_number")
    except ZeroDivisionError:
        print("Error: Division by zero")
    except IndexError:
        print("Error: Index out of range")
    except ValueError:
        print("Error: Invalid value")

process_data("divide")
process_data("index")
process_data("convert")

# ========== CATCHING MULTIPLE EXCEPTIONS ==========
print("\n" + "=" * 60)
print("4. CATCHING MULTIPLE EXCEPTIONS IN ONE BLOCK")
print("=" * 60)

def safe_operation():
    try:
        # Could raise any of these errors
        value = int(input("Enter a number (or skip): ") or "invalid")
        result = 100 / value
        return result
    except (ValueError, ZeroDivisionError) as e:
        print(f"Error: {e}")
        return None

# Note: We'll skip input in this script
print("(Input would be handled here)")

# ========== ELSE CLAUSE ==========
print("\n" + "=" * 60)
print("5. ELSE CLAUSE - Runs if no exception")
print("=" * 60)

def divide_numbers(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
    else:
        print(f"Success: {a} / {b} = {result}")

divide_numbers(10, 2)
divide_numbers(10, 0)

# ========== FINALLY CLAUSE ==========
print("\n" + "=" * 60)
print("6. FINALLY CLAUSE - Always executes")
print("=" * 60)

def open_file(filename):
    try:
        print(f"Opening file: {filename}")
        # Simulate file operations
        if filename == "error.txt":
            raise FileNotFoundError("File not found")
        print("File processed")
    except FileNotFoundError as e:
        print(f"Error: {e}")
    finally:
        print("Closing file...")

open_file("data.txt")
print()
open_file("error.txt")

# Practical file handling example
print("\nFile handling with finally:")
try:
    print("Simulating file: opening...")
    data = "File content"
    print(f"Read: {data}")
except IOError:
    print("Error reading file")
finally:
    print("File closed (finally block)")

# ========== RAISING EXCEPTIONS ==========
print("\n" + "=" * 60)
print("7. RAISING EXCEPTIONS")
print("=" * 60)

def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age seems unrealistic")
    return True

# Valid case
try:
    validate_age(25)
    print("Age validation passed")
except ValueError as e:
    print(f"Validation error: {e}")

# Invalid case
try:
    validate_age(-5)
except ValueError as e:
    print(f"Validation error: {e}")

# ========== CUSTOM EXCEPTIONS ==========
print("\n" + "=" * 60)
print("8. CUSTOM EXCEPTIONS")
print("=" * 60)

class InsufficientFundsError(Exception):
    """Raised when account has insufficient funds"""
    pass

class InvalidAmountError(Exception):
    """Raised when amount is invalid"""
    pass

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Amount must be positive")
        if amount > self.balance:
            raise InsufficientFundsError(f"Need ${amount}, have ${self.balance}")
        self.balance -= amount
        return f"Withdrew ${amount}. New balance: ${self.balance}"

# Usage
account = BankAccount(100)

try:
    print(account.withdraw(50))
except (InvalidAmountError, InsufficientFundsError) as e:
    print(f"Transaction error: {e}")

try:
    print(account.withdraw(100))
except (InvalidAmountError, InsufficientFundsError) as e:
    print(f"Transaction error: {e}")

# ========== CHAINING EXCEPTIONS ==========
print("\n" + "=" * 60)
print("9. EXCEPTION CHAINING")
print("=" * 60)

def convert_and_process(data):
    try:
        try:
            number = int(data)
        except ValueError as e:
            raise ValueError(f"Could not convert '{data}' to int") from e
    except ValueError as e:
        print(f"Processing error: {e}")

convert_and_process("abc")

# ========== CONTEXT MANAGERS ==========
print("\n" + "=" * 60)
print("10. CONTEXT MANAGERS - WITH STATEMENT")
print("=" * 60)

# Simulating file context manager
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        print(f"Opening {self.filename}")
        self.file = f"<file: {self.filename}>"
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing {self.filename}")
        self.file = None

# Using context manager
with FileManager("data.txt", "r") as f:
    print(f"Using file: {f}")

# ========== PRACTICAL EXAMPLES ==========
print("\n" + "=" * 60)
print("11. PRACTICAL EXAMPLES")
print("=" * 60)

# Example 1: Data validation
def parse_user_data(data_string):
    try:
        parts = data_string.split(",")
        name = parts[0]
        age = int(parts[1])
        if age < 0 or age > 150:
            raise ValueError("Invalid age")
        return {"name": name, "age": age}
    except IndexError:
        print("Error: Invalid format (expected 'name,age')")
        return None
    except ValueError:
        print("Error: Age must be a valid number")
        return None

result = parse_user_data("John,30")
print(f"Parsed: {result}")

result = parse_user_data("Jane,invalid")
print(f"Parsed: {result}")

# Example 2: Safe division
def safe_divide(a, b, default=0):
    try:
        return a / b
    except ZeroDivisionError:
        print("Warning: Dividing by zero, returning default")
        return default
    except TypeError:
        print("Error: Invalid types for division")
        return default

print(f"10 / 2 = {safe_divide(10, 2)}")
print(f"10 / 0 = {safe_divide(10, 0)}")
print(f"'a' / 2 = {safe_divide('a', 2)}")

# Example 3: Configuration validation
def load_config(config_dict):
    try:
        required_keys = ["host", "port", "database"]
        for key in required_keys:
            if key not in config_dict:
                raise KeyError(f"Missing required key: {key}")
        
        port = int(config_dict["port"])
        if not (0 < port < 65536):
            raise ValueError("Port must be 1-65535")
        
        return config_dict
    except (KeyError, ValueError) as e:
        print(f"Config error: {e}")
        return None
    finally:
        print("Config validation complete")

config = {"host": "localhost", "port": "8000", "database": "mydb"}
result = load_config(config)

# ========== EXCEPTION HIERARCHY ==========
print("\n" + "=" * 60)
print("12. EXCEPTION HIERARCHY")
print("=" * 60)

print("""
BaseException
├── SystemExit
├── KeyboardInterrupt
└── Exception
    ├── StopIteration
    ├── ArithmeticError (ZeroDivisionError, OverflowError)
    ├── AssertionError
    ├── AttributeError
    ├── EOFError
    ├── ImportError
    ├── LookupError (IndexError, KeyError)
    ├── MemoryError
    ├── NameError
    ├── OSError (FileNotFoundError)
    ├── RuntimeError
    ├── SyntaxError
    ├── SystemError
    ├── TypeError
    ├── ValueError
    └── ... and many more
""")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY - EXCEPTION HANDLING")
print("=" * 60)
print("""
Keyword         | Purpose
----------------|----------------------------------------
try             | Block that may raise exception
except          | Catch specific exception
else            | Run if no exception occurred
finally         | Always runs
raise           | Throw an exception
with            | Context manager (automatic cleanup)

Common Exceptions:
- ValueError: Invalid value
- TypeError: Wrong type
- IndexError: Index out of range
- KeyError: Dictionary key not found
- FileNotFoundError: File doesn't exist
- ZeroDivisionError: Division by zero
- AttributeError: Attribute doesn't exist
""")

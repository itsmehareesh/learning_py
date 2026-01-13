#!/usr/bin/env python3
"""
================================================================================
PYTHON LEARNING PATH - QUICK REFERENCE GUIDE
================================================================================

This file serves as a quick reference for all the important Python concepts
covered in this learning resource.

Created: January 2025
Total Files: 12 Python concept files + 1 README
================================================================================
"""

# ============================================================================
# LEARNING STRUCTURE
# ============================================================================

LEARNING_STRUCTURE = {
    "Level 1 - Basics": {
        "Topics": ["Variables", "Data Types", "Operators"],
        "Files": [
            "01_Basics/01_variables_and_datatypes.py",
            "01_Basics/02_operators.py"
        ],
        "Key Learning": [
            "int, float, str, bool types",
            "Type conversion",
            "Arithmetic, logical, comparison operators",
            "Operator precedence"
        ]
    },
    
    "Level 2 - Data Structures": {
        "Topics": ["Lists", "Tuples", "Dictionaries", "Sets"],
        "Files": [
            "02_DataStructures/01_lists.py",
            "02_DataStructures/02_tuples.py",
            "02_DataStructures/02_dictionaries.py",
            "02_DataStructures/03_sets.py"
        ],
        "Key Learning": [
            "Creating and manipulating collections",
            "Indexing and slicing",
            "Collection methods",
            "Comprehensions",
            "Mutability vs Immutability"
        ]
    },
    
    "Level 3 - Control Flow": {
        "Topics": ["Conditionals", "Loops"],
        "Files": [
            "03_ControlFlow/01_if_else.py",
            "03_ControlFlow/02_loops.py"
        ],
        "Key Learning": [
            "if-elif-else statements",
            "for and while loops",
            "break and continue",
            "Nested loops",
            "enumerate() and zip()"
        ]
    },
    
    "Level 4 - Functions": {
        "Topics": ["Function Definition", "Parameters", "Scope"],
        "Files": [
            "04_Functions/01_functions.py"
        ],
        "Key Learning": [
            "Defining functions",
            "Parameters and return values",
            "Default arguments",
            "*args and **kwargs",
            "Lambda functions",
            "Variable scope"
        ]
    },
    
    "Level 5 - OOP": {
        "Topics": ["Classes", "Inheritance", "Polymorphism"],
        "Files": [
            "05_OOP/01_oop_basics.py"
        ],
        "Key Learning": [
            "Class definition and objects",
            "Methods and attributes",
            "Inheritance and super()",
            "Polymorphism",
            "Encapsulation (private attributes)",
            "Composition",
            "Abstract classes"
        ]
    },
    
    "Level 6 - Exception Handling": {
        "Topics": ["Error Handling", "Custom Exceptions"],
        "Files": [
            "06_ExceptionHandling/01_exception_handling.py"
        ],
        "Key Learning": [
            "try-except blocks",
            "Multiple exception handling",
            "else and finally",
            "raise and custom exceptions",
            "Context managers (with statement)"
        ]
    },
    
    "Level 7 - Advanced": {
        "Topics": ["Decorators", "Generators", "Comprehensions"],
        "Files": [
            "08_AdvancedConcepts/01_advanced.py"
        ],
        "Key Learning": [
            "List/dict/set comprehensions",
            "Generators and yield",
            "Decorators and function wrapping",
            "map(), filter(), reduce()",
            "Closures",
            "Type hints",
            "Itertools"
        ]
    }
}

# ============================================================================
# QUICK REFERENCE - BUILT-IN TYPES
# ============================================================================

BUILTIN_TYPES = """
Type        Constructor      Mutable    Example
-----------  ---------------  ---------  ----------------
int()        int(5)           No         5, -10, 0
float()      float(3.14)      No         3.14, 2.0
str()        str("hi")        No         "hello", 'world'
bool()       bool(1)          No         True, False
list()       [1, 2, 3]        Yes        [1, "a", 3.14]
tuple()      (1, 2, 3)        No         (1, 2, 3)
dict()       {"a": 1}         Yes        {"key": "value"}
set()        {1, 2, 3}        Yes        {1, 2, 3}
"""

# ============================================================================
# QUICK REFERENCE - CONTROL FLOW
# ============================================================================

CONTROL_FLOW = """
IF-ELIF-ELSE:
    if condition:
        # code
    elif other_condition:
        # code
    else:
        # code

FOR LOOP:
    for item in iterable:
        # code

WHILE LOOP:
    while condition:
        # code

BREAK & CONTINUE:
    break       # Exit loop
    continue    # Skip to next iteration
"""

# ============================================================================
# QUICK REFERENCE - COMMON METHODS
# ============================================================================

COMMON_METHODS = {
    "String Methods": {
        ".upper()": "Convert to uppercase",
        ".lower()": "Convert to lowercase",
        ".strip()": "Remove whitespace",
        ".replace()": "Replace substring",
        ".split()": "Split by delimiter",
        ".join()": "Join iterable",
        ".startswith()": "Check prefix",
        ".endswith()": "Check suffix"
    },
    
    "List Methods": {
        ".append()": "Add to end",
        ".extend()": "Add multiple items",
        ".insert()": "Insert at position",
        ".remove()": "Remove first occurrence",
        ".pop()": "Remove and return item",
        ".sort()": "Sort in place",
        ".reverse()": "Reverse in place",
        ".count()": "Count occurrences",
        ".index()": "Find position"
    },
    
    "Dict Methods": {
        ".keys()": "Get all keys",
        ".values()": "Get all values",
        ".items()": "Get key-value pairs",
        ".get()": "Get value safely",
        ".pop()": "Remove and return",
        ".update()": "Merge with another dict",
        ".clear()": "Remove all items"
    },
    
    "Set Methods": {
        ".add()": "Add element",
        ".remove()": "Remove element",
        ".discard()": "Remove if exists",
        ".union()": "Combine sets",
        ".intersection()": "Common elements",
        ".difference()": "Elements in first only"
    }
}

# ============================================================================
# QUICK REFERENCE - FUNCTIONS SIGNATURE EXAMPLES
# ============================================================================

FUNCTION_SIGNATURES = """
Basic function:
    def func():
        return result

With parameters:
    def func(a, b):
        return a + b

With default values:
    def func(a, b=5):
        return a + b

With *args:
    def func(*args):
        for arg in args:
            print(arg)

With **kwargs:
    def func(**kwargs):
        for key, value in kwargs.items():
            print(key, value)

With both:
    def func(*args, **kwargs):
        pass

With type hints:
    def func(a: int, b: int) -> int:
        return a + b

Lambda:
    square = lambda x: x ** 2
"""

# ============================================================================
# QUICK REFERENCE - COMMON PATTERNS
# ============================================================================

COMMON_PATTERNS = """
COMPREHENSIONS:
    # List comprehension
    [x**2 for x in range(5)]
    
    # Dict comprehension
    {x: x**2 for x in range(5)}
    
    # Set comprehension
    {x for x in [1, 1, 2, 2, 3]}

UNPACKING:
    a, b, c = [1, 2, 3]
    a, *middle, b = [1, 2, 3, 4, 5]
    a, b = b, a  # Swap

CONTEXT MANAGERS:
    with open('file.txt') as f:
        data = f.read()

GENERATOR:
    def count_up(n):
        i = 0
        while i < n:
            yield i
            i += 1

DECORATOR:
    @decorator
    def func():
        pass

EXCEPTION HANDLING:
    try:
        # code
    except ExceptionType as e:
        # handle error
    else:
        # no error
    finally:
        # cleanup
"""

# ============================================================================
# QUICK REFERENCE - OOP PATTERNS
# ============================================================================

OOP_PATTERNS = """
BASIC CLASS:
    class Dog:
        def __init__(self, name):
            self.name = name
        
        def bark(self):
            return f"{self.name} says Woof!"

INHERITANCE:
    class Animal:
        def __init__(self, name):
            self.name = name
    
    class Dog(Animal):
        def __init__(self, name, breed):
            super().__init__(name)
            self.breed = breed

POLYMORPHISM:
    class Cat(Animal):
        def speak(self):
            return "Meow"
    
    class Dog(Animal):
        def speak(self):
            return "Woof"

ENCAPSULATION:
    class Account:
        def __init__(self, balance):
            self.__balance = balance  # Private
        
        def get_balance(self):
            return self.__balance

ABSTRACT CLASS:
    from abc import ABC, abstractmethod
    
    class Animal(ABC):
        @abstractmethod
        def speak(self):
            pass

COMPOSITION:
    class Engine:
        pass
    
    class Car:
        def __init__(self):
            self.engine = Engine()  # Has-a relationship
"""

# ============================================================================
# COMMON ERRORS AND FIXES
# ============================================================================

COMMON_ERRORS = {
    "IndentationError": "Code block not properly indented",
    "NameError": "Variable not defined or typo in name",
    "TypeError": "Wrong data type for operation",
    "ValueError": "Correct type but invalid value",
    "IndexError": "List index out of range",
    "KeyError": "Dictionary key doesn't exist",
    "AttributeError": "Object doesn't have that attribute",
    "ZeroDivisionError": "Dividing by zero",
    "FileNotFoundError": "File doesn't exist",
    "ImportError": "Module not found"
}

# ============================================================================
# HOW TO RUN THE FILES
# ============================================================================

RUNNING_GUIDE = """
1. Run a single file:
   python 01_Basics/01_variables_and_datatypes.py

2. Run all files in a folder:
   python 01_Basics/*.py

3. Run a file and keep it open:
   python -i 01_Basics/01_variables_and_datatypes.py

4. In interactive shell:
   python
   >>> exec(open('01_Basics/01_variables_and_datatypes.py').read())

5. Check syntax without running:
   python -m py_compile 01_Basics/01_variables_and_datatypes.py

6. View file without running:
   cat 01_Basics/01_variables_and_datatypes.py
"""

# ============================================================================
# LEARNING CHECKLIST
# ============================================================================

LEARNING_CHECKLIST = """
LEVEL 1 - BASICS:
  [ ] Understand int, float, str, bool types
  [ ] Know how to convert between types
  [ ] Understand all operators
  [ ] Know operator precedence

LEVEL 2 - DATA STRUCTURES:
  [ ] Create and manipulate lists
  [ ] Create and manipulate tuples
  [ ] Create and manipulate dictionaries
  [ ] Create and manipulate sets
  [ ] Use list/dict comprehensions
  [ ] Understand mutability

LEVEL 3 - CONTROL FLOW:
  [ ] Write if-elif-else statements
  [ ] Write for loops
  [ ] Write while loops
  [ ] Use break and continue
  [ ] Use enumerate() and zip()

LEVEL 4 - FUNCTIONS:
  [ ] Define functions
  [ ] Use parameters and arguments
  [ ] Use default parameters
  [ ] Use *args and **kwargs
  [ ] Write lambda functions
  [ ] Understand scope

LEVEL 5 - OOP:
  [ ] Create classes
  [ ] Understand inheritance
  [ ] Implement polymorphism
  [ ] Use encapsulation
  [ ] Use composition
  [ ] Understand abstract classes

LEVEL 6 - EXCEPTION HANDLING:
  [ ] Write try-except blocks
  [ ] Handle multiple exceptions
  [ ] Use else and finally
  [ ] Create custom exceptions
  [ ] Use context managers

LEVEL 7 - ADVANCED:
  [ ] Write list/dict/set comprehensions
  [ ] Understand generators
  [ ] Write decorators
  [ ] Use map, filter, reduce
  [ ] Understand closures
  [ ] Add type hints
"""

# ============================================================================
# NEXT STEPS
# ============================================================================

NEXT_STEPS = """
After learning all concepts:

1. BUILD PROJECTS:
   - Calculator
   - To-Do List Application
   - Quiz Game
   - Weather API Client
   - Personal Finance Tracker

2. PRACTICE PROBLEMS:
   - LeetCode (Python problems)
   - HackerRank
   - CodeWars
   - Project Euler

3. READ OTHERS' CODE:
   - GitHub repositories
   - Open source projects
   - Popular Python packages

4. CONTRIBUTE:
   - Fix bugs in open source
   - Submit PRs with improvements
   - Help other learners

5. SPECIALIZE:
   - Web Development (Django, Flask)
   - Data Science (pandas, numpy, scikit-learn)
   - Automation (scripts, web scraping)
   - Machine Learning (TensorFlow, PyTorch)
   - Game Development (Pygame)
"""

# ============================================================================
# DISPLAY INFORMATION
# ============================================================================

if __name__ == "__main__":
    print("=" * 80)
    print("PYTHON LEARNING RESOURCE - COMPLETE REFERENCE")
    print("=" * 80)
    print()
    
    print("📁 LEARNING STRUCTURE:")
    print("-" * 80)
    for level, info in LEARNING_STRUCTURE.items():
        print(f"\n{level}")
        print(f"  Topics: {', '.join(info['Topics'])}")
        print(f"  Files: {len(info['Files'])} files")
        for file in info['Files']:
            print(f"    - {file}")
    
    print("\n" + "=" * 80)
    print("📚 QUICK REFERENCE AVAILABLE:")
    print("-" * 80)
    print("- BUILTIN_TYPES: All data types")
    print("- CONTROL_FLOW: If, for, while syntax")
    print("- COMMON_METHODS: String, list, dict, set methods")
    print("- FUNCTION_SIGNATURES: Different function patterns")
    print("- COMMON_PATTERNS: Comprehensions, decorators, etc.")
    print("- OOP_PATTERNS: Classes, inheritance, etc.")
    print("- COMMON_ERRORS: Errors and how to fix them")
    print("- RUNNING_GUIDE: How to run the files")
    print("- LEARNING_CHECKLIST: Track your progress")
    print("- NEXT_STEPS: What to do after learning")
    
    print("\n" + "=" * 80)
    print("🚀 GET STARTED:")
    print("-" * 80)
    print("1. Open: 01_Basics/01_variables_and_datatypes.py")
    print("2. Read all comments and explanations")
    print("3. Run the file: python 01_Basics/01_variables_and_datatypes.py")
    print("4. Modify examples and experiment")
    print("5. Move to next file")
    print()
    print("=" * 80)
    print("Total Files: 12 Python concept files")
    print("Total Topics: 40+ core Python concepts")
    print("Total Examples: 200+ practical examples")
    print("Total Lines of Code: 5000+")
    print("=" * 80)

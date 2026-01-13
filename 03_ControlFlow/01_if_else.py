"""
CONTROL FLOW - IF/ELIF/ELSE STATEMENTS
=======================================
Control flow determines which code blocks execute based on conditions.
"""

# ========== IF STATEMENTS ==========
print("=" * 60)
print("1. IF STATEMENTS - Execute code if condition is true")
print("=" * 60)

age = 18

if age >= 18:
    print(f"Age {age}: You are an adult")

# With variable assignment
temperature = 25
if temperature > 20:
    print(f"Temperature {temperature}°C: It's warm outside")

# ========== IF-ELSE STATEMENTS ==========
print("\n" + "=" * 60)
print("2. IF-ELSE STATEMENTS")
print("=" * 60)

score = 45

if score >= 50:
    print(f"Score {score}: PASS")
else:
    print(f"Score {score}: FAIL")

# Number classification
num = 7
if num % 2 == 0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")

# ========== IF-ELIF-ELSE STATEMENTS ==========
print("\n" + "=" * 60)
print("3. IF-ELIF-ELSE STATEMENTS - Multiple conditions")
print("=" * 60)

grade = 85

if grade >= 90:
    print(f"Grade {grade}: A")
elif grade >= 80:
    print(f"Grade {grade}: B")
elif grade >= 70:
    print(f"Grade {grade}: C")
elif grade >= 60:
    print(f"Grade {grade}: D")
else:
    print(f"Grade {grade}: F")

# Traffic light
light = "yellow"

if light == "red":
    print("Stop!")
elif light == "yellow":
    print("Caution")
elif light == "green":
    print("Go!")
else:
    print("Invalid light")

# ========== NESTED IF STATEMENTS ==========
print("\n" + "=" * 60)
print("4. NESTED IF STATEMENTS")
print("=" * 60)

age = 25
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("Get a driving license")
else:
    print("You are too young to drive")

# Login example
username = "admin"
password = "secret123"

entered_username = "admin"
entered_password = "secret123"

if entered_username == username:
    if entered_password == password:
        print("Login successful!")
    else:
        print("Wrong password")
else:
    print("User not found")

# ========== COMPARISON WITH AND/OR ==========
print("\n" + "=" * 60)
print("5. USING AND/OR IN CONDITIONS")
print("=" * 60)

age = 25
income = 50000

# AND - both conditions must be true
if age >= 21 and income >= 30000:
    print(f"Age {age}, Income {income}: Eligible for loan")

# OR - at least one condition must be true
if age < 18 or income < 20000:
    print("Does not meet criteria")
else:
    print("Meets criteria")

# Multiple conditions
marks = 80
attendance = 85

if marks >= 70 and attendance >= 75:
    print(f"Marks {marks}, Attendance {attendance}: Passed")
elif marks >= 70 or attendance >= 75:
    print("Marginal pass")
else:
    print("Failed")

# ========== NOT OPERATOR ==========
print("\n" + "=" * 60)
print("6. USING NOT OPERATOR")
print("=" * 60)

is_raining = False

if not is_raining:
    print("It's not raining, we can go out")

# List membership
fruits = ["apple", "banana", "orange"]
fruit = "grape"

if fruit not in fruits:
    print(f"{fruit} is not in our fruit list")

# ========== IN OPERATOR ==========
print("\n" + "=" * 60)
print("7. MEMBERSHIP CHECKS WITH 'IN'")
print("=" * 60)

allowed_countries = ["USA", "UK", "Canada", "Australia"]
user_country = "UK"

if user_country in allowed_countries:
    print(f"{user_country} is allowed")

# Check if substring exists
name = "JavaScript"
if "Script" in name:
    print(f"'{name}' contains 'Script'")

# Check item in list of tuples
credentials = [("user1", "pass1"), ("user2", "pass2")]
if ("user1", "pass1") in credentials:
    print("Valid credentials")

# ========== TERNARY OPERATOR ==========
print("\n" + "=" * 60)
print("8. TERNARY OPERATOR (Inline If-Else)")
print("=" * 60)

# Single line if-else
age = 25
status = "Adult" if age >= 18 else "Minor"
print(f"Age {age}: {status}")

# With calculations
score = 55
result = "Pass" if score >= 50 else "Fail"
print(f"Score {score}: {result}")

# Nested ternary (not recommended for readability)
grade = 75
category = "Excellent" if grade >= 90 else "Good" if grade >= 75 else "Average" if grade >= 50 else "Poor"
print(f"Grade {grade}: {category}")

# ========== PRACTICAL EXAMPLES ==========
print("\n" + "=" * 60)
print("9. PRACTICAL EXAMPLES")
print("=" * 60)

# BMI Calculator
height = 1.75  # meters
weight = 70    # kg
bmi = weight / (height ** 2)

print(f"Height: {height}m, Weight: {weight}kg, BMI: {bmi:.1f}")
if bmi < 18.5:
    print("Category: Underweight")
elif bmi < 25:
    print("Category: Normal weight")
elif bmi < 30:
    print("Category: Overweight")
else:
    print("Category: Obese")

# Day of week
day_number = 3

if day_number == 1:
    day = "Monday"
elif day_number == 2:
    day = "Tuesday"
elif day_number == 3:
    day = "Wednesday"
elif day_number == 4:
    day = "Thursday"
elif day_number == 5:
    day = "Friday"
elif day_number == 6:
    day = "Saturday"
elif day_number == 7:
    day = "Sunday"
else:
    day = "Invalid"

print(f"\nDay number {day_number}: {day}")

# Discount calculation
purchase = 250

if purchase >= 500:
    discount = purchase * 0.20
elif purchase >= 300:
    discount = purchase * 0.10
elif purchase >= 100:
    discount = purchase * 0.05
else:
    discount = 0

final_price = purchase - discount
print(f"\nPurchase: ${purchase}")
print(f"Discount: ${discount:.2f}")
print(f"Final price: ${final_price:.2f}")

# ========== COMMON PITFALLS ==========
print("\n" + "=" * 60)
print("10. COMMON PITFALLS")
print("=" * 60)

# Pitfall 1: Comparing with == instead of =
print("Pitfall 1: Using = vs ==")
x = 5
if x == 5:  # Correct: comparison
    print("x equals 5")

# Pitfall 2: Checking empty list/string
print("\nPitfall 2: Checking empty collections")
my_list = []
if not my_list:  # Correct way
    print("List is empty")

my_list = [1, 2, 3]
if my_list:  # Correct way
    print("List is not empty")

# Pitfall 3: Truthiness
print("\nPitfall 3: Truthiness of values")
value = 0
if value:
    print("Value is truthy")
else:
    print("Value is falsy (0 is falsy)")

value = ""
if value:
    print("Value is truthy")
else:
    print("Value is falsy (empty string is falsy)")

# Pitfall 4: Order matters with elif
print("\nPitfall 4: Order of elif statements")
score = 85
if score >= 60:
    print("Pass")
elif score >= 80:  # This will never execute if score is >= 80
    print("High pass")

# Correct order:
if score >= 80:
    print("High pass")
elif score >= 60:
    print("Pass")

# ========== SUMMARY ==========
print("\n" + "=" * 60)
print("SUMMARY - CONTROL FLOW")
print("=" * 60)
print("""
Structure           | Purpose
--------------------|-----------------------------------------------
if condition:       | Execute if condition is true
else:               | Execute if above condition is false
elif condition:     | Check additional condition
and                 | Both conditions must be true
or                  | At least one must be true
not                 | Negates condition
in / not in         | Check membership
==, !=, <, >, <=   | Comparison operators
value if cond else  | Ternary operator (inline if-else)
""")

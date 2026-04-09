# calculator.py

# 1. Get input from the user
print("--- Simple Addition Calculator ---")
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

# 2. Convert text to numbers and calculate
# We use float() so the user can use decimals like 5.5
result = float(num1) + float(num2)

# 3. Display the answer
print(f"The total sum is: {result}
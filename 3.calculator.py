# Simple Calculator

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Select operation: +, -, *, /")
op = input("Enter operator: ")

if op == '+':
    print("Result:", a + b)
elif op == '-':
    print("Result:", a - b)
elif op == '*':
    print("Result:", a * b)
elif op == '/':
    print("Result:", a / b)
else:
    print("Invalid operator!")

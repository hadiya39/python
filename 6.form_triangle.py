# Check if 3 sides can form a triangle


#logic: sum of any 2 sidesof triangle must be greater than 3rd side

a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

if (a + b > c) and (a + c > b) and (b + c > a):
    print("The sides can form a triangle.")
else:
    print("The sides cannot form a triangle.")


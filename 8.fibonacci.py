#using loops, print fibonacci series
n=int(input("enter number of terms in fibonacci series:"))
a=0
b=1

for i in range(n):
    print(a,end=" ")
    a,b = b,a+b

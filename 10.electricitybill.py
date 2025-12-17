#calculate monthly electriity bill for multiple cusomers
# i) input no of customers
# ii)input name and units used
# iii)compute bill : 0-100 units=2.5/unit, 101-200 unit=3.9/unit, >200 units= 5.0/unit
# iv) display each bill and revenue collected


num=int(input("enter number of customrs:"))
revenue=0

for i in range(num):
    name=input("enter name of customer:")
    units=float(input("enter the no. of units used:"))

    if units>0 and units<=100:
        bill=units*2.5

    elif units>100 and units<=200:
        bill=100*2.5 + (units-100)*3.9   

    elif units>200:
        bill=100*2.5 + 100*3.9 + (units-200)*5.0

    print(f"{name}'s bill = rs{bill:.2f}")
    revenue += bill 

print(f"\nTotal revenue collected = rs{revenue:.2f}")    
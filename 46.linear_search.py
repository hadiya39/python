# implement linear search
arr=[1,2,3,4,5,6,9,45,32,56]
x=int(input("enter the element to search:"))
found=False
for num in arr:
    if num==x:
        found=True
        break

if found:
      print("found")

else:
     print("Not found")
        
        
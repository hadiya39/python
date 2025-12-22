# remove spaces from a string
str=input("enter string")
result=""
for ch in str:
    if ch!=" ":
        result=result+ch
print(result)
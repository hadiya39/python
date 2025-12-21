# find the largest number in a list
arr = [3, 7, 2, 9, 4]
largest = arr[0]

for x in arr:
    if x > largest:
        largest = x

print("Largest =", largest)

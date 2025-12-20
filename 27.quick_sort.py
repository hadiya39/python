def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]
    left = []
    right = []

    for i in arr[1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)


n = int(input("Enter number of elements: "))
array = []
i = 0

while i < n:
    array.append(int(input("Enter element: ")))
    i += 1

sorted_arr = quick_sort(array)
print("Sorted array =", sorted_arr)


                





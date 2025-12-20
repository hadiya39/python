# reverse an array with in place

arr=[1,2,3,4,5]
print("forward array=",arr)
start=0
end=len(arr)-1

while start<end:
    arr[start],arr[end]=arr[end],arr[start]
    start+=1
    end-=1

print("reverserd array=",arr)

    
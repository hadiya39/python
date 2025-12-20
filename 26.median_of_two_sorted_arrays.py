# find the median of two sorted arrays 

arr1=[1,2,3]
arr2=[5,7,8]

arr=arr1+arr2
arr.sort()

n=len(arr)

if n%2 !=0:
    median=arr[n//2]

else:
    median=(arr[n//2-1]+arr[n//2])/2
   
print(median)
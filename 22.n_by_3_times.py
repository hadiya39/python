# find all elements that appear more than n/3 times
def elements(nums):
    n = len(nums)          
    limit = n // 3        

    count = {}            

    for x in nums:
        if x in count:
            count[x] += 1
        else:
            count[x] = 1

    result = []

    for x in count:
        if count[x] > limit:
            result.append(x)

    return result


arr = [1,2,3,1,1,2,1,4,4,4]
print(elements(arr))

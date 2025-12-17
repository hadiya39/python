# return true if array can be partitioned into two subsets of equal sum
def partition(numbers):
    total = sum(numbers)
    
    if total % 2 != 0:
        return False
    
    target = total // 2

    possible_sums = [0]
    
    for num in numbers:
        new_sum = []
        for element in possible_sums:
            new_sum.append(element + num)
        possible_sums += new_sum
        
        if target in possible_sums:
            return True
    
    return False

print(partition([1, 5, 11, 5]))  
print(partition([1, 2, 3, 5]))  
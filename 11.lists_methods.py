#create list. apply the following methods, append, extend, insert,
# remove, pop, index, count, sort, reverse, copy, len. min,max sum, in,del
list=[1,2,3,4,5]

#append()
list=list.append(6)
print("after append,list:",list)

#extend()
list=list.extend([7,8,9])
print("list after extend:", list)

#insert()
list=list.insert(2,2.5) #insert 2.5 at index 2
print("list after extend:", list)

#remove()
list=list.remove(1) #removes first instance of element in list

#pop()
popped = list.pop()  # removes last element
print("After pop:", list)
print("Popped element:", popped)

#index
print("index of 3=",list.index(3))

#count()
print("count of 2:",list.count(2)) # counts number of times the elemet is in the list

#sort()
print("after sorting:",list.sort())

#reverse()
print("after reversing the list, list:",list.reverse())

#copy()
copied= list.copy()
print("copied list:",copied)

#len()
print("length of list:",list.len())

# min(), max(), sum()
print("Minimum:", min(list))
print("Maximum:", max(list))
print("Sum:", sum(list))

#'in' – check if an element exists in the list
print("Is 5 in list?", 5 in list)

# del – delete element by index
del list[1]
print("After del:", list)
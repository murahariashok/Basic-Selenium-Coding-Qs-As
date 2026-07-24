import copy

list1 =[[2,3],[4,5]]
list2 = copy.copy(list1)

list2[1][0] = 100
print(list2)
print(list1)


#deepcopy
list11 =[[2,3],[4,5]]

lis3 = copy.deepcopy(list11)

lis3[1][1] = 200
print(lis3)
print(list11)
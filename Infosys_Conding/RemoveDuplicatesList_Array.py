

#10. Remove Duplicates from List/Array
arr=[1,2,3,2,1,5]

# print(list(set(arr)))  #[1, 2, 3, 5]
list = []

for i in arr:
    if i not in list:
        list.append(i)

print(list) #[1, 2, 3, 5]


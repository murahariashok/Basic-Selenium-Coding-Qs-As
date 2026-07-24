#Given an array (6, 8, 11, 6, 7, 18) and a target sum of 17, write a program to
# find the indices of any two elements whose sum equals the target

list_num = (6, 8, 11, 6, 7, 18)
target = 15

for i in range(len(list_num)):
   for j in range(i+1,len(list_num)):
       if list_num[i]+list_num[j] == target:
           print(i , j )

list_num = (6, 8, 11, 6, 7, 18)
target = 17

for i in range(len(list_num)):
    for j in range(i + 1, len(list_num)):
        if list_num[i] + list_num[j] == target:
            print(i, j)
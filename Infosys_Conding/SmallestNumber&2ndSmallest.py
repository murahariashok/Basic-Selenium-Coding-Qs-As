
#7. smallest  Number + second smallest number

arr=[20,50,10,80,5,55,78,34,11,17]

small_num = arr[0]
small_2num = arr[1]

for i in arr:
    if i<small_num:
        small_2num = small_num
        small_num = i
    elif small_num>i and small_2num>i:
        small_2num = i

print(small_num) 
print(small_2num)
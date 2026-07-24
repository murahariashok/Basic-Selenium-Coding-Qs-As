
# 6. Largest Number in Array + Smallest number
arr=[20,50,10,80,5,55,78,34,11,17]

lar_num = arr[0]
lar_2num = arr[0]

for i in arr:
    if i>lar_num:
        lar_2num = lar_num
        lar_num = i
    elif lar_num>i and lar_2num<i:
        lar_2num = i

print(lar_num) #80
print(lar_2num) #78

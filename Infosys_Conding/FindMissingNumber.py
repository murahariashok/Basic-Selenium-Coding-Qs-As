

#5. Find Missing Number
num = [1,2,3,5,6]
miss_num = 0
for i in range(1,len(num)+6):
    if i not in num:
        miss_num = i
        break

print(miss_num) #4
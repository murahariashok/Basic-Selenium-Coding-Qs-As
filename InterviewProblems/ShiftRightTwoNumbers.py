

nums = [10,20,30,40,50]

total = sum(nums)//5
new_list = nums[2:]
for i in nums:
    if i<total:
        new_list.append(i)
print("Shift right of 2 numbers : ", new_list) #Shift right of 2 numbers :  [30, 40, 50, 10, 20]

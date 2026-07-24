nums = [7,3,5,4,6,3,4,9]

rep_nums =[]
for i in nums:
    if (nums.count(i)>1) and i not in rep_nums:
        rep_nums.append(i)
print(rep_nums)

nums = [7,3,5,4,6]
target = 12

for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if(nums[i]+nums[j] == 12):
            print(nums[i], nums[j])
            print(nums.index(nums[i]), nums.index(nums[j]))
            break
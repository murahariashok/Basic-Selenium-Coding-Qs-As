
#Find duplicate elements in a list
numbers = [10, 20, 30, 20, 40, 10, 50, 30]
duplicate_num = []

for i in numbers:
    if numbers.count(i)> 1:
        duplicate_num.append(i)
print(set(duplicate_num))

duplicate_num1 = []
for num in numbers:
    if numbers.count(num) > 1 and num not in duplicate_num1:
        duplicate_num1.append(num)
print(duplicate_num1)


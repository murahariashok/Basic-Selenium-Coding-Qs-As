
numbers = [34,67,98,56,12,36,64,38,65,97,11]

first_high = numbers[0]
second_high = numbers[0]
first_low =numbers[0]
second_low = numbers[0]

for i in numbers:
    if i > first_high:
        second_high = first_high
        first_high = i
    elif first_high>i  and second_high<i:
        second_high = i

    if i <first_low:
        second_low =  first_low
        first_low = i
    elif first_low>i and second_low<i:
        second_low = i

print(first_high)
print(second_high)
print(first_low)
print(second_low)
